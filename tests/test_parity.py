import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from generate_data import build
from parity import run_checks


def test_clean_migration_passes(tmp_path):
    db = str(tmp_path / "clean.duckdb")
    build(db, plant_errors=False)
    assert not any(run_checks(db).values())


def test_planted_errors_are_caught(tmp_path):
    db = str(tmp_path / "bad.duckdb")
    build(db, plant_errors=True)
    results = run_checks(db)
    assert results["missing_rows"] == 1
    assert results["duplicate_ids"] == 1
    assert results["null_values"] == 1
    assert results["changed_rows"] == 2  # the null price and the changed price
    assert results["price_total_difference"] > 0
    
    
def test_invalid_price_is_caught(tmp_path):
    import duckdb

    db = str(tmp_path / "negative.duckdb")
    build(db, plant_errors=False)
    con = duckdb.connect(db)
    con.execute("update migrated_sales set price = -1 where sale_id = 1")
    con.close()
    assert run_checks(db)["invalid_prices"] == 1
