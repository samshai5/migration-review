# Runbook: a parity check fails

1. Run `python scripts/parity.py` and note which checks say FAIL.
2. Find the affected `sale_id` values before changing anything.
   - `missing_rows` / `unexpected_rows`: compare the IDs in both tables.
   - `duplicate_ids`: check whether a load ran twice or a join fans out.
   - `null_values` / `changed_rows`: compare column types and transformations.
3. Fix the migration step, not the migrated data by hand.
4. Reload and rerun the checks. Every line should say PASS.
5. Record the cause and the fix in the pull request.
