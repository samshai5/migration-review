"""Compare legacy and migrated tables. Exits 1 if any check fails."""
import sys

import duckdb

CHECKS = {
    "missing_rows": """select count(*) from legacy_sales l
        where not exists (select 1 from migrated_sales m where m.sale_id = l.sale_id)""",
    "unexpected_rows": """select count(*) from migrated_sales m
        where not exists (select 1 from legacy_sales l where l.sale_id = m.sale_id)""",
    "duplicate_ids": """select count(*) from
        (select sale_id from migrated_sales group by sale_id having count(*) > 1)""",
    "null_values": """select count(*) from migrated_sales
        where sale_id is null or make is null or sale_date is null or price is null""",
    "invalid_prices": "select count(*) from migrated_sales where price <= 0",
    "changed_rows": """select count(distinct l.sale_id) from legacy_sales l
        join migrated_sales m using (sale_id)
        where l.make is distinct from m.make
           or l.sale_date is distinct from m.sale_date
           or l.price is distinct from m.price""",
    "price_total_difference": """select
        abs((select coalesce(sum(price), 0) from legacy_sales)
          - (select coalesce(sum(price), 0) from migrated_sales))""",
}


def run_checks(db_path="data/sales.duckdb"):
    con = duckdb.connect(db_path, read_only=True)
    try:
        return {name: con.execute(sql).fetchone()[0] for name, sql in CHECKS.items()}
    finally:
        con.close()


def main():
    results = run_checks()
    for name, value in results.items():
        print(f"{'FAIL' if value else 'PASS'}  {name}: {value}")
    sys.exit(1 if any(results.values()) else 0)


if __name__ == "__main__":
    main()
