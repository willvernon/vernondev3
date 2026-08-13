---
title: Sentinel — Threat & Sentiment Detection
slug: twitter-live-sentiment
year: 2026
summary: Real-time pipeline ingesting tweets and classifying sentiment and threat content with VADER plus a zero-shot transformer.
github: https://github.com/willvernon/twitter_threat_pipeline
homepage: ""
order: 2
---

Capstone for *DTSA 5506 Data Mining* at CU Boulder. A real-time social-media pipeline that ingests live tweets via the X API v2, scores sentiment with VADER, classifies threat content with a zero-shot transformer (`facebook/bart-large-mnli`), and persists results to a normalized SQLite store.

## What's built

- **Ingestion** — X API v2 recent search, 24-hour rolling windows, English-only, retweets excluded
- **Spam filtering** — keyword-based removal of promotional and giveaway content (high prevalence on high-profile accounts)
- **Sentiment scoring** — VADER compound scores with standard ±0.05 thresholds for positive / neutral / negative
- **Threat classification** — `facebook/bart-large-mnli` zero-shot across `non_threat`, `implied_threat`, `harassment`, `incitement`
- **Context flagging** — post-processing heuristic that suppresses false positives on gaming and streamer language without overwriting the original label
- **Persistence** — normalized SQLite schema across three tables joined by `tweet_id`

## Two findings worth surfacing

**API sentiment diverges sharply from the algorithmic feed.** Brave Browser launch coverage came in at 92.5% positive in the raw API stream, against an impression of widespread negative reception from algorithmically curated personal feeds the same day. The algorithm amplifies engagement, not representativeness — a meaningful caution for anyone treating their own feed as a proxy for public sentiment.

**Spam materially distorts sentiment.** Unfiltered Elon Musk tweets returned 63.75% positive, inflated by giveaway-and-prize scam content. After keyword-based filtering removed 25 of 80 tweets, the positive share dropped to 50.9% — far more consistent with public perception.

## Stack

Python 3.10, `httpx`, `vaderSentiment`, Hugging Face `transformers`, SQLite, `pandas`. Engineering hygiene via pre-commit, gitleaks, and nbstripout; GitHub Actions for CI; Postman for API exploration.

Full evaluation across five datasets (politics, tech, gaming, consumer brands) is in the [paper](https://github.com/willvernon/twitter_threat_pipeline/blob/main/Threat_and_Sentiment_Detection.pdf) — Sections 4.2–4.3 cover the sentiment and threat distributions.
