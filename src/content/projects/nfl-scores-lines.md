---
title: NFL Scores & Lines Dataset
slug: nfl-scores-lines
year: 2025
summary: Public dataset pairing NFL box scores with historical betting lines, 1999–2024 seasons.
github: https://github.com/willvernon/NFL_Scores_Lines
homepage: ''
order: 5
---

Every NFL game from 1999 through 2024, with the result and the betting lines in the same row. It's built on the [nflverse](https://github.com/nflverse) packages. I wanted anyone doing sports analytics to have a clean starting point, without having to scrape the data, reconcile it and write the join themselves.

## What's in it

Three CSVs:

- **`betting_data_99-25.csv`:** `game_id`, `season`, `week`, `game_type`, home and away teams and scores, `spread_line`, `total_line`, over/under odds, moneylines, and spread odds for both sides
- **`nfl_teams.csv`:** team details: abbreviation, name, division, conference, team colors, and logo URLs (ESPN, Wikipedia, league)
- **`nfl_stadiums.csv`:** 120 stadiums, including closed and international ones: location, roof type (outdoor, indoor or retractable), climate, surface, capacity, the years each opened and closed, coordinates, elevation, and a linked weather station. Some older stadiums are missing details.

## What you can do with it

Backtest a betting strategy. Train a score-prediction model and compare it to the market. Chart actual results against where the line opened. Add divisions, conferences and team colors to your own analysis without typing them in by hand.
