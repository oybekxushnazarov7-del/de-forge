/*
  Day 1, SQL task 1: Active customers in Samarkand
  Topic  : WHERE with AND, ORDER BY
  Brief  : Call list of active customers in the Samarkand region.
  Solved : 2026-12-29 on DE Forge (result checked against the reference on SQL Server)
*/

select customer_id, first_name, last_name, phone
from core.customers
where is_active = 1 and region_id = 6
order by last_name, first_name, customer_id
