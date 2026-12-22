# shipment-status-template (stand-in)

A small shipment-status service for the guarded-pipeline project.

**This is not the course's original starter.** The assignment's template link was an unfilled placeholder
(`INSERT_TEMPLATE_OWNER`), so this equivalent was rebuilt from the assignment text. It has the same starting
point: 9 failed and 6 passed tests, and 6 lint errors. Fernhill Logistics is fictional.

```
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements-dev.txt
python -m pytest -q              # 9 failed, 6 passed
ruff check .                     # 6 errors
python -m shipment_status.server # POST /status on port 8080
```

- `FEATURE_REQUEST.md`: the feature to build
- `CONVENTIONS.md`: the team's rules
- `hook_samples/`: sample events for testing a PreToolUse hook
