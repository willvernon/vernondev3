---
title: 'Statline: Local NFL Lakehouse'
slug: statline
year: 2025
summary: 'Local NFL lakehouse: Python ingest into DuckLake, 14 dbt models building a star schema, run with Prefect.'
github: https://github.com/willvernon/Statline
homepage: ''
order: 1
---

I kept rebuilding the same public NFL sources for hobby models. The sources were fine; the glue wasn't. Statline is the pipeline that keeps that data clean and queryable, so it's ready when I need it.

It's a local medallion pipeline. Python pulls historical data with `nflreadpy` into DuckLake (bronze). dbt cleans it into staging views (silver) and builds a star schema of player-game and team-game facts (gold). Prefect runs bronze → silver → gold as a weekly flow.

## Stack (and the pivot)

I first planned it on Databricks with Unity Catalog and Delta. One sport and about 25 seasons of box scores doesn't need distributed compute, so I kept it on a single machine:

- **Extract:** Python + `nflreadpy`
- **Storage:** DuckLake (SQL catalog + Parquet)
- **Transform:** dbt + `dbt-duckdb` (7 silver staging views, 5 gold dimension and fact tables, 2 season aggregates)
- **Orchestration:** Prefect (local server)

## Data model (gold)

- `fact_player_game`: one row per player per game
- `fact_team_game`: one row per team per game
- `dim_player`, `dim_team`, `dim_game`
- `agg_player_season`, `agg_team_season`: one row per player or team per season, rolled up from the facts

Bronze keeps the source's shape. Silver cleans, renames and filters. Gold is the star schema, meant for analysis and, down the road, a sports app.

## Where it stands

Done: bronze ingest, silver staging, gold marts and the Prefect flow. Not built yet: live game feeds and other sports.
