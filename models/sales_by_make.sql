select make, count(*) as sales, sum(price) as revenue
from {{ ref('stg_legacy_sales') }}
group by make
