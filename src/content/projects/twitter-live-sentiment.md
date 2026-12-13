---
title: 'X/Twitter Threat Analysis Pipeline'
slug: twitter-live-sentiment
year: 2025
summary: 'Rolling 24-hour X API pipeline: spam filter, VADER sentiment, and a zero-shot threat classifier, stored in SQLite.'
github: https://github.com/willvernon/twitter_threat_pipeline
homepage: ''
order: 3
---

My capstone for _DTSA 5506 Data Mining_ at CU Boulder. The pipeline pulls posts from the X API v2 over a rolling 24-hour window, filters out spam and non-English posts, scores sentiment with VADER, runs the negative posts through a zero-shot transformer (`facebook/bart-large-mnli`) to classify threats, and saves the results to a three-table SQLite database.

## What's built

- **Ingestion:** X API v2 recent search, 24-hour rolling windows, English only, no retweets
- **Spam filtering:** keyword-based removal of promotional and giveaway posts
- **Sentiment scoring:** VADER compound scores with the standard ±0.05 thresholds for positive / neutral / negative
- **Threat classification:** `facebook/bart-large-mnli` zero-shot across `non_threat`, `implied_threat`, `harassment` and `incitement`, run only on negative posts
- **Context flagging:** a post-processing check that tags gaming and streamer slang for human review without overwriting the original label
- **Storage:** a normalized SQLite schema, three tables joined by `tweet_id`

## Two things I found

**The raw data and the feed told different stories.** Posts about the Brave Browser launch came in 92.5% positive in the raw API data. The same day, algorithm-curated feeds made the reception look mostly negative. The feed shows what gets engagement, and that isn't the same as what's typical.

**Spam skews sentiment a lot.** Unfiltered results for Elon Musk came back 63.75% positive, pushed up by giveaway and prize scams. After the keyword filter removed 25 of the 80 tweets, the positive share dropped to 50.9%.

## Stack

Python 3.13, `requests`, `pandas`, `vaderSentiment`, Hugging Face `transformers` (`facebook/bart-large-mnli`), SQLite. Managed with `uv`.

The full evaluation across five datasets (politics, tech, gaming, consumer brands) is in the [paper](https://github.com/willvernon/twitter_threat_pipeline/blob/main/Threat_and_Sentiment_Detection.pdf). Sections 4.2–4.3 cover the sentiment and threat results.
