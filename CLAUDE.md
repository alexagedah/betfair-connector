# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

`betfair-connector` is a Python 3.12 wrapper around the Betfair Exchange JSON-RPC API. The library is forked from `betfairlightweight` (see [__version__.py](src/betfair_connector/__version__.py)) and trimmed to the subset of endpoints used by the surrounding `toxic_flow` snooker betting system: login, keep-alive, logout, betting, account.

Every endpoint method returns plain Python dictionaries typed as `TypedDict`s (camelCase keys, matching Betfair's wire format). There is no runtime resource-wrapping layer.

The public surface is the `APIClient` class plus filter helpers and a curated set of TypedDicts re-exported from [__init__.py](src/betfair_connector/__init__.py).

## Commands

Install editable with dev extras:

```
pip install -e .[dev]
```

Run the test suite (note: [tests/](tests/) is currently empty):

```
pytest
```

Run a single test:

```
pytest tests/path/to/test_file.py::TestClass::test_name
```

## Required environment

`APIClient()` takes no credential arguments — it reads everything from the environment at construction time (see [baseclient.py](src/betfair_connector/baseclient.py)):

- `BETFAIR_USERNAME`
- `BETFAIR_PASSWORD`
- `BETFAIR_API_KEY`
- `BETFAIR_CERTS_DIR` — directory containing a `.crt`/`.cert` + `.key` pair for mTLS login

If these are unset or the certs directory is missing a pair, client construction raises `KeyError` or `CertsError` respectively.

## Architecture

### Layering

`APIClient` (in [apiclient.py](src/betfair_connector/apiclient.py)) inherits from `BaseClient` and, in `__init__`, (1) reads credentials from env vars via `BaseClient`, (2) instantiates endpoint objects as attributes (`login`, `keep_alive`, `logout`, `betting`, `account`), and (3) **immediately calls `self.login()`** — just constructing the client performs a network round-trip. There is no separate "configure, then log in" step.

- `BaseClient` ([baseclient.py](src/betfair_connector/baseclient.py)) owns session state: URLs (`identity_uri`, `identity_cert_uri`, `api_uri`, `navigation_uri`), `session_token`, `_login_time`, and the `session_expired` / `cert` / `*_headers` properties consumed by endpoint classes.
- `BaseEndpoint` ([endpoints/baseendpoint.py](src/betfair_connector/endpoints/baseendpoint.py)) implements the shared JSON-RPC `request()` method used by every non-auth endpoint: POST to `{api_uri}betting/json-rpc/v1` (account uses `{api_uri}account/json-rpc/v1`, set via `Account.url`), wrap errors in `APIError`, parse via `compat.json`, and run `_error_handler` against the `result`/`error` fields.
- Auth endpoints (`Login`, `KeepAlive`, `Logout`) hit different URLs and do **not** follow the JSON-RPC pattern. `Login.request` uses `identity_cert_uri + "certlogin"` with form-urlencoded body, `login_headers`, and the mTLS `cert` tuple — this is the only place the client certificate is actually sent.

### Per-endpoint method pattern

Every Betfair API method in [endpoints/betting.py](src/betfair_connector/endpoints/betting.py) and [endpoints/account.py](src/betfair_connector/endpoints/account.py) follows this shape:

```python
def list_events(self, filter=market_filter(), locale=None, session=None):
    params = clean_locals(locals())
    method = "%s%s" % (self.URI, "listEvents")
    (response, response_json, elapsed_time) = self.request(method, params, session)
    return self.process_response(response_json)
```

When adding a new method, follow this pattern exactly:

1. `clean_locals(locals())` ([utils.py](src/betfair_connector/utils.py)) drops `self`/`session`/`params`/`lightweight` and any `None` values, then snake_case → camelCase every remaining key so the dict matches Betfair's wire format.
2. Method name is `self.URI + "<betfairMethodName>"` (e.g. `Betting.URI = "SportsAPING/v1.0/"`, `Account.URI = "AccountAPING/v1.0/"`).
3. `process_response` returns the `result` field of the JSON-RPC envelope as-is. The annotated return type should be the relevant TypedDict (or `list[...]` thereof) from [resources/](src/betfair_connector/resources/).

### Filters

Request bodies use camelCase Betfair-shaped dicts. Build them via [filters.py](src/betfair_connector/filters.py) helpers (`market_filter`, `time_range`, etc.) rather than hand-rolling dicts — these helpers handle the `from_` → `from` rename and snake_case → camelCase conversion. `time_range` accepts `datetime` and ISO-formats it.

### Resources

All resource types are `TypedDict`s (not runtime classes) with **camelCase** field names matching Betfair's JSON exactly. Response types default to `total=False` because Betfair omits null fields; use `typing.Required[...]` to mark fields the API always populates.

Layout:

- [resources/betting/](src/betfair_connector/resources/betting/) — one module per response group (`event_result.py`, `market_book.py`, `place_orders.py`, etc.). `__init__.py` re-exports.
- [resources/account/](src/betfair_connector/resources/account/) — `account_details.py`, `account_funds.py`, `account_statement.py`, `currency_rate.py`.
- [resources/auth/](src/betfair_connector/resources/auth/) — `login_response.py`, `keep_alive_response.py`, `logout_response.py`.
- [resources/__init__.py](src/betfair_connector/resources/__init__.py) — flat re-export of every TypedDict in the package.

Top-level [__init__.py](src/betfair_connector/__init__.py) re-exports a curated subset (Event, EventResult, EventType, ClearedOrderSummary, ClearedOrderSummaryReport, CurrentOrder, CurrentOrderSummaryReport, MarketBook, ExchangePrices, PriceSize, Runner) because call sites use them as type annotations (`list[betfair_connector.Event]`). Add new top-level re-exports only when there's demonstrated caller use.

### Compat

[compat.py](src/betfair_connector/compat.py) opportunistically imports `orjson` and `ciso8601` for faster JSON / ISO-8601 parsing and falls back to stdlib if unavailable. Neither is a declared dependency; installing them is a pure performance optimisation.

### `lightweight` kwarg

`APIClient(lightweight=True)` is accepted for backward compatibility and **ignored** — endpoints always return plain dicts. Do not remove the kwarg; callers in `toxic_flow/betfair-setup/` still pass it.

## Conventions specific to this repo

- Credentials come from env vars only — do not add constructor parameters for username/password/app_key/certs. Keeping the surface env-driven is what lets the surrounding `toxic_flow` scripts and Docker containers inject config without code changes.
- Keep the `clean_locals(locals())` idiom when adding endpoint methods. Renaming a parameter silently changes the wire-level field name (snake_case → camelCase).
- Do not commit anything from `BETFAIR_CERTS_DIR` or log env var values.
