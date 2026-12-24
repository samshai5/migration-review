# Migration Review: data parity checks

Checks whether data survived a move from a legacy table to a migrated one.

**Stack:** Python, SQL, dbt, DuckDB, pytest, GitHub Actions

## What it does
- Generates 1,000 rows of synthetic automotive sales data
- Plants four errors in the migrated copy: a missing row, a duplicate, a null and a changed value
- Runs SQL parity checks: missing and unexpected rows, duplicates, nulls, changed rows, price totals
- Builds dbt models with `unique` and `not_null` tests
- Runs dbt and pytest on every push and pull request

## Run it
```bash
pip install -r requirements.txt
python scripts/generate_data.py
dbt build --profiles-dir .
python scripts/parity.py   # exits 1: the planted errors are found
pytest -q
```

See the [runbook](docs/runbook.md) for what to do when a check fails.

## Planned
AI-drafted migration reviews verified against query results, and a read-only MCP server.
