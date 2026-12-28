/*
  Day 0, SQL task 1: Your first query
  Topic  : COUNT and column aliases
  Brief  : Count the customers in the practice database.
  Solved : 2026-12-28 on DE Forge (result checked against the reference on SQL Server)
*/

-- Count the rows of core.customers
select count(*) as customers from core.customers
