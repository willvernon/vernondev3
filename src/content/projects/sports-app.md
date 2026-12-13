---
title: 'Sports App: Mobile Sports Tracker'
slug: sports-app
year: 2026
summary: 'Mobile-first sports tracker: every league you follow in one feed, with odds, stats and video a tap away. Next.js, installable as a PWA.'
github: https://github.com/willvernon/Sports-App
homepage: ''
order: 4
---

I don't like most sports apps. The big ones feel like side projects for the networks behind them, built to push ads and their own content more than to serve sports fans and data nerds. The few that aren't tied to a network tend to have little style or weak UX.

I want an app that gets me where I want to go and shows me what I want to see in as few taps as possible, built around comparison, stats and research instead of just a score bug and a box score. This is the first version: a mobile-first tracker with everything you follow in one feed.

## Three levels of detail

- **No taps:** the card shows the score, clock, network and the main betting line.
- **One tap:** the card opens in place with the full spread, total and moneyline, the game leaders and the last play. It never leaves the feed, so you can scan a whole slate's odds without losing your spot.
- **Tap the score:** opens the full game page, one long scroll with a sticky menu for overview, odds, stats, plays, news and video. Sections with no data for that sport drop out of the menu instead of showing up empty.

The **All** feed merges every league you follow into one slate: live games first, then upcoming games by start time, then finals. Games with a team you follow stay pinned to the top. Filtering by league happens on the slate that's already loaded, so it's instant.

## Under the hood

- **Eleven leagues from one config file.** NFL, NBA, WNBA, MLB, NHL, college football and basketball, the PGA Tour, EPL, Champions League and MLS. Adding a league is one entry in `leagues.ts`. Golf was the interesting one: it's a leaderboard, not two teams, so the data model has two event shapes (`MatchEvent | FieldEvent`) that still share the same feed, favorite button and video section.
- **Preferences in a cookie.** The feed is rendered on the server, so the server needs to know your leagues before it renders. Keeping them in a cookie means it fetches only your leagues on the first load, with no flash of the wrong games.
- **Swappable data providers.** Odds (The Odds API) and video (YouTube) sit behind small interfaces with a mock version, so the app runs without any API keys. Add a key and the real provider takes over with no other code changes.
- **Repeatable sample data.** The sample data comes from a seeded generator, so the same game always has the same score and odds, and the page doesn't reshuffle on refresh.

## Where it stands

Scores and stats come from ESPN's public JSON endpoints, but that connection hasn't been tested against live ESPN traffic yet. If a call fails, the app falls back to the sample data. Not built yet: push notifications, offline support and live auto-refresh.

## Stack

Next.js 15 (App Router), React 19, TypeScript and Tailwind CSS v4, installable to your home screen as a PWA.
