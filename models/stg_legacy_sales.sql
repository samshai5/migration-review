select sale_id, make, sale_date, price
from {{ source('raw', 'legacy_sales') }}
