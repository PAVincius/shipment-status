# shipment-status

A Python service that answers shipment-status requests from a SQLite database.

- Follow `CONVENTIONS.md`.
- Test: `python -m pytest -q`
- Lint: `ruff check .`
- `shipment_status/service.py` builds the reply, `windows.py` holds the delivery-window code, `store.py` reads
  the database and applies `migrations/` in name order, and `server.py` is the HTTP entry point.
