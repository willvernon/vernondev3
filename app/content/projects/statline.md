---
title: Statline — Local NFL Lakehouse
slug: statline
year: 2026
summary: Production-style sports data pipeline on a fully local lakehouse stack — DuckDB/DuckLake, dbt, and Dagster.
github: https://github.com/willvernon/Statline
homepage: ""
order: 1
---

Local medallion pipeline for historical NFL data. Python ingest from `nflreadpy` lands in DuckLake bronze; dbt builds silver staging and gold star-schema marts (player-game and team-game facts); Dagster orchestrates bronze → silver → gold as local assets.

I kept rebuilding the same public NFL sources for hobby models. The sources were fine; the glue wasn't. Statline is the production-style pipeline so the data is already in a clean, queryable place when I need it — and a walkthrough-able portfolio piece for data engineer roles.

## Stack (and the pivot)

Originally scoped for Databricks + Unity Catalog + Delta. One sport and ~25 seasons of box scores does not need distributed compute, so it stayed on a single-machine stack:

- **Extract** — Python + `nflreadpy`
- **Storage** — DuckLake (SQL catalog + Parquet)
- **Transform** — dbt + `dbt-duckdb`
- **Orchestration** — Dagster local assets (`dagster-dbt`)

## Data model (gold)

- `fact_player_game` — one row per player per game
- `fact_team_game` — one row per team per game
- `dim_player`, `dim_team`, `dim_game`

Bronze stays source-shaped. Silver is clean/rename/filter. Gold is the star schema for analysis and a sports app.

Done: bronze ingest, silver staging, gold marts, local Dagster. Not built yet: live game feeds, multi-sport.
