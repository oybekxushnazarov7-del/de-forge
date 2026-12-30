/*
  Day 1, SQL task 2: The ten priciest products
  Topic  : TOP with ORDER BY
  Brief  : Ten most expensive active products.
  Solved : 2026-12-31 on DE Forge (result checked against the reference on SQL Server)
*/

-- Your query
select top 10 product_id, product_name, price
from market.products
order by price desc
