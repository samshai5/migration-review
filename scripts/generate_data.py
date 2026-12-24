"""Create synthetic 'legacy' and 'migrated' sales data in DuckDB, with planted errors."""
import random
import sys

import duckdb

DB = "data/sales.duckdb"
MAKES = ["Toyota", "Ford", "Honda", "Chevrolet", "Nissan"]


def build(db_path=DB, plant_errors=True, rows=1000, seed=42):
    rng = random.Random(seed)
    legacy = [
        (i, rng.choice(MAKES), f"2026-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
         rng.randint(15000, 60000))
        for i in range(1, rows + 1)
    ]
    migrated = list(legacy)
    if plant_errors:
        del migrated[10]                                  # one missing row
        migrated.append(migrated[20])                     # one duplicate
        migrated[30] = (*migrated[30][:3], None)          # one null price
        migrated[40] = (*migrated[40][:3], migrated[40][3] + 500)  # one changed price

    con = duckdb.connect(db_path)
    for name, data in (("legacy_sales", legacy), ("migrated_sales", migrated)):
        con.execute(f"create or replace table {name} "
                    "(sale_id integer, make varchar, sale_date date, price integer)")
        con.executemany(f"insert into {name} values (?, ?, ?, ?)", data)
    con.close()


if __name__ == "__main__":
    build(plant_errors="--clean" not in sys.argv)
    print(f"Wrote {DB}")
