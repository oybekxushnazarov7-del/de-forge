/*
  Day 0, SQL task 2: Meet the regions
  Topic  : ORDER BY
  Brief  : List all regions in id order.
  Solved : 2026-12-29 on DE Forge (result checked against the reference on SQL Server)
*/

-- All rows of core.regions, in order
select region_id, region_name, macro_zone
from core.regions
order by region_id
