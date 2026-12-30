# DE Forge: data engineering practice log

Hands-on practice in **T-SQL (SQL Server)** and **Python**, built up day by day.

Every file in this repository is a solution I wrote on [DE Forge](https://oybekxushnazarov7-del.github.io/de-forge-site/). SQL solutions are checked against a reference result on a real SQL Server database, and Python solutions against automated tests, before they land here.

## Progress

| Day | Focus | SQL | Python | Last solved |
|-----|-------|-----|--------|-------------|
| 00 | Workshop setup | 2 / 2 | 1 / 1 | 2026-12-29 |
| 01 | Filtering rows and core Python | 2 / 16 | 5 / 11 | 2026-12-31 |

**Total:** 10 tasks solved, 1.0 hours of focused practice, 4 active days.

## Topics covered so far

| Day | SQL | Python |
|-----|-----|--------|
| 01 | SELECT, WHERE, ORDER BY, TOP, NULL, CASE | strings, lists, loops, functions |

## How this repository is organised

- `day-NN-topic/sql/` holds the T-SQL solutions, one file per task.
- `day-NN-topic/python/` holds the Python solutions, one file per task.
- `day-NN-topic/project/` holds the larger scripts I wrote in VS Code against the real server.
- Each file starts with the task title, its topic and the date it was solved.

The practice database models a fictional Uzbek super-app (marketplace, payments and HR) with about 50,000 rows, and an event log with 200,000 rows for performance work.
