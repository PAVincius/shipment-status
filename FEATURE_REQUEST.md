# Feature request: a delivery window in every status reply

Customers ask when their parcel will arrive. Add a delivery window to every status reply.

## Behavior

1. Every reply has a `delivery_window` field: `{"earliest": "YYYY-MM-DD", "latest": "YYYY-MM-DD"}`.
2. The window counts business days (Monday to Friday) after the ship date:

   | Service level | Earliest | Latest |
   | --- | --- | --- |
   | `standard` | 2 | 4 |
   | `express` | 1 | 2 |

3. An unknown service level raises `ValueError`.
4. An in-transit reply's `message` also ends with the window, such as
   `Your parcel is on its way. Expected delivery: Tue 6 Oct to Thu 8 Oct.`
5. A parcel that is delivered, or that has no ship date, has `"delivery_window": null` and an unchanged message.

## Data

Shipments need a `service_level` column, text, not null, with the default `standard`. Add it with a migration.

## Done when

`python -m pytest -q` reports 15 passed, and `ruff check .` reports no errors.
Fill in the two functions in `shipment_status/windows.py`; the tests call them by name.
