# betfair-connector

A Python 3.12 wrapper around the [Betfair Exchange JSON-RPC API](https://developer.betfair.com/en/exchange-api/). Forked from [betfairlightweight](https://github.com/betcode-org/betfair) and trimmed to the subset of endpoints used by the `toxic_flow` snooker betting system: **login**, **keep-alive**, **logout**, **betting**, and **account**.

Every endpoint method returns plain Python dictionaries typed as `TypedDict`s, with camelCase keys matching Betfair's wire format. There is no runtime resource-wrapping layer.

## Installation

Install editable from the repo root:

```bash
pip install -e .
```

With dev extras (pytest):

```bash
pip install -e .[dev]
```

### Optional performance dependencies

`betfair_connector.compat` opportunistically imports [`orjson`](https://pypi.org/project/orjson/) and [`ciso8601`](https://pypi.org/project/ciso8601/) for faster JSON and ISO-8601 parsing. Neither is a declared dependency — installing them is a pure performance optimisation.

## Required environment

`APIClient()` takes no credential arguments. Credentials are read from the environment at construction time:

| Variable | Description |
| --- | --- |
| `BETFAIR_USERNAME` | Betfair account username |
| `BETFAIR_PASSWORD` | Betfair account password |
| `BETFAIR_API_KEY` | Betfair application key |
| `BETFAIR_CERTS_DIR` | Directory containing a `.crt`/`.cert` + `.key` pair for mTLS login |

If any variable is unset, construction raises `KeyError`. If the certs directory is missing a matching pair, it raises `CertsError`.

## Quick start

```python
from betfair_connector import APIClient
from betfair_connector.filters import market_filter

client = APIClient()  # reads env vars and logs in immediately

event_types = client.betting.list_event_types()
events = client.betting.list_events(
    filter=market_filter(event_type_ids=["6"])  # snooker
)

funds = client.account.get_account_funds()

client.logout()
```

Constructing `APIClient` performs a network round-trip — there is no separate "configure, then log in" step.

## Architecture

### Layering

- [`APIClient`](src/betfair_connector/apiclient.py) inherits from `BaseClient`, instantiates the endpoint objects as attributes (`login`, `keep_alive`, `logout`, `betting`, `account`), and calls `self.login()` in `__init__`.
- [`BaseClient`](src/betfair_connector/baseclient.py) owns session state: URLs, `session_token`, `_login_time`, and the `session_expired` / `cert` / `*_headers` properties consumed by endpoint classes.
- [`BaseEndpoint`](src/betfair_connector/endpoints/baseendpoint.py) implements the shared JSON-RPC `request()` method. Betting posts to `{api_uri}betting/json-rpc/v1`; account posts to `{api_uri}account/json-rpc/v1`.
- Auth endpoints (`Login`, `KeepAlive`, `Logout`) do not follow the JSON-RPC pattern. `Login.request` uses `identity_cert_uri + "certlogin"` with a form-urlencoded body and the mTLS `cert` tuple — this is the only place the client certificate is sent.

### Per-endpoint method pattern

Every Betfair API method in [betting.py](src/betfair_connector/endpoints/betting.py) and [account.py](src/betfair_connector/endpoints/account.py) follows the same shape:

```python
def list_events(self, filter=market_filter(), locale=None, session=None):
    params = clean_locals(locals())
    method = "%s%s" % (self.URI, "listEvents")
    (response, response_json, elapsed_time) = self.request(method, params, session)
    return self.process_response(response_json)
```

`clean_locals` (in [utils.py](src/betfair_connector/utils.py)) drops `self`/`session`/`params`/`lightweight` and any `None` values, then converts snake_case keys to camelCase so the dict matches Betfair's wire format.

### Filters

Request bodies use camelCase Betfair-shaped dicts. Build them via the helpers in [filters.py](src/betfair_connector/filters.py) (`market_filter`, `time_range`, `price_projection`, `place_instruction`, `limit_order`, `cancel_instruction`, `replace_instruction`, `update_instruction`, etc.) rather than hand-rolling dicts — these helpers handle the `from_` → `from` rename and snake_case → camelCase conversion. `time_range` accepts `datetime` and ISO-formats it.

```python
from datetime import datetime, timedelta, timezone
from betfair_connector.filters import market_filter, time_range

now = datetime.now(timezone.utc)
filter_ = market_filter(
    event_type_ids=["6"],
    market_type_codes=["MATCH_ODDS"],
    market_start_time=time_range(from_=now, to=now + timedelta(days=1)),
)
```

### Resources

All resource types are `TypedDict`s (not runtime classes) with camelCase field names matching Betfair's JSON exactly. Response types default to `total=False` because Betfair omits null fields; `typing.Required[...]` marks fields the API always populates.

Layout under [src/betfair_connector/resources/](src/betfair_connector/resources/):

- [betting/](src/betfair_connector/resources/betting/) — one module per response group (`event_result.py`, `market_book.py`, `place_orders.py`, etc.).
- [account/](src/betfair_connector/resources/account/) — `account_details.py`, `account_funds.py`, `account_statement.py`, `currency_rate.py`.
- [auth/](src/betfair_connector/resources/auth/) — `login_response.py`, `keep_alive_response.py`, `logout_response.py`.
- [__init__.py](src/betfair_connector/resources/__init__.py) — flat re-export of every TypedDict.

The top-level [__init__.py](src/betfair_connector/__init__.py) re-exports a curated subset used as type annotations by callers: `Event`, `EventResult`, `EventType`, `ClearedOrderSummary`, `ClearedOrderSummaryReport`, `CurrentOrder`, `CurrentOrderSummaryReport`, `MarketBook`, `ExchangePrices`, `PriceSize`, `Runner`.

## Other modules

- [enums.py](src/betfair_connector/enums.py) — Enum constants for Betfair error codes (`ApingException`, `ExecutionReportErrorCode`, `InstructionReportErrorCode`), login exceptions (`LoginExceptions`), market status, and streaming protocol enums. Used internally for error handling and response interpretation.
- [metadata.py](src/betfair_connector/metadata.py) — Betfair API rate limits and request weight constants (transaction limits, order limits, market data request weights, currency parameters). Reference data from the [Betfair developer docs](https://developer.betfair.com/exchange-api/).
- [processing.py](src/betfair_connector/processing.py) — `format_timestamp_column(df, column_name)` — formats a DataFrame timestamp column to `%Y-%m-%d %H:%M:%S` string format. This is the canonical timestamp formatter used by callers before uploading data to the database.

## Exceptions

All custom exceptions live in [exceptions.py](src/betfair_connector/exceptions.py) and inherit from `BetfairError`:

- `CertsError` — raised when no valid cert/key pair is found in `BETFAIR_CERTS_DIR`.
- `LoginError`, `KeepAliveError`, `LogoutError` — raised when the respective auth flow fails.
- `APIError` — raised when a JSON-RPC call returns an `error` field, or when the HTTP layer fails.
- `StatusCodeError`, `InvalidResponse` — raised on non-200 responses or unparseable bodies.

## Session management

`BaseClient` exposes a `session_expired` property that returns `True` once half of the 12-hour session timeout has elapsed since login. Callers in long-running processes should call `client.keep_alive()` periodically (e.g. on `session_expired`) to refresh the token.

## The `lightweight` kwarg

`APIClient(lightweight=True)` is accepted for backward compatibility and **ignored** — endpoints always return plain dicts. The kwarg is kept because existing `toxic_flow` call sites still pass it.

## Testing

The [tests/](tests/) directory is currently empty.

```bash
pytest
```

## Conventions

- Credentials come from env vars only. Do not add constructor parameters for username/password/app_key/certs — keeping the surface env-driven is what lets the surrounding `toxic_flow` scripts and Docker containers inject config without code changes.
- Keep the `clean_locals(locals())` idiom when adding endpoint methods. Renaming a parameter silently changes the wire-level field name (snake_case → camelCase).
- Do not commit anything from `BETFAIR_CERTS_DIR` or log env var values.

## Upstream

Forked from [betcode-org/betfair](https://github.com/betcode-org/betfair) (`betfairlightweight`) v2.20.3. Original author: Liam Pauling. Licensed MIT.
