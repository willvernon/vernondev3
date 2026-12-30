---
title: 'agent-context: Topic Notes for Coding Agents'
slug: agent-context
year: 2026
summary: "A write-up on keeping agent context from confusing the model, plus commands that load one topic's notes on demand and log what changed."
github: https://github.com/willvernon/agent-context
homepage: ''
order: 1
---

Agents treat everything in their context as relevant. If I put details about a project from two years ago into high-level instructions, the agent will find ways to force that project into as many tasks as it can relate it to. That's context confusion: information that doesn't help the current task still shapes the answer. When two pieces of context disagree, that's context clash. This repo is my write-up on how to keep that from happening, and a small tool that loads topic notes only when I ask for them.

The write-up, [Guide to Agent Context](https://github.com/willvernon/agent-context/blob/main/Guide%20to%20Agent%20Context.md), is the main piece. The commands implement the lowest, most specific layer of the architecture it describes. They also work on their own.

## The argument

Three rules:

1. Near absolute minimal instruction without losing quality of instruction.
2. Zero specifics of subtopics inside the highest level memory or context.
3. Every layer is additive. Each layer supports the one before it and should refrain from replacing it.

Additive is a goal, not something the harness enforces. Most harnesses just stack the files together and nothing ranks them. If two layers conflict, that's a bug in the context. The agent then has to stop and ask, or guess and pick one.

The layers run from general to specific. The higher the layer, the more every extra line costs, because it rides along on every task.

- **Soul** is my global instruction file: how the agent should operate no matter the task. In most harnesses that isn't the real system prompt. Claude Code sends it as context the model can decide to skip.
- **AGENTS.md** is additive instruction for the current directory: what the project is, what it's for, and its rules and formatting. Still no specifics on any one thing inside.
- **Skills and topic context** are the most specific layer. I pull them in with a slash command. A fresh agent doesn't waste tokens and time guessing what was done before and why.

A line goes in the most general layer where it's true for every task that loads that layer. If it's false for even some of those tasks, it belongs lower. Hard "never" rules belong in the harness (permissions, hooks, sandboxing), not in notes the model can ignore after compaction.

## The tool

Each topic lives in its own folder under one configured directory:

- `overview.md` is the short state file: current setup, key decisions and why, and dead ends. It starts with `Last verified: YYYY-MM-DD`.
- `devlog.md` is the raw history, newest first. Only the newest five entries import, because old entries can contradict newer ones. The log is never pruned.
- `runbook.md` is optional procedure documentation. It is not imported.

I import one or more named topics with a slash command. The importer loads `overview.md` and those recent devlog entries, skips a topic if a secret scan finds a possible credential, and returns a receipt such as `imported home-network (overview.md, devlog x5)`. Unknown names and missing files are reported without stopping other valid imports. I work from those notes instead of re-exploring.

When I finish, `/wrap` adds or updates a devlog entry for each used topic and keeps one session line at the top of `Agent Log.md`. It rewrites `overview.md` when a standing fact stops being true, and updates the `Last verified` line. Re-wrapping updates the session's existing entry instead of duplicating it.

Imported context stays for the rest of the session. When I switch topics, I start a fresh session or a subagent instead of stacking unrelated topics. The secret skip is enforced in the importer, not left as a rule the model may skip.

## Stack

Python 3 standard library for the shared importer (`scripts/topic.py`). Native plugins or extensions for OpenCode, Pi and Hermes. Prompt commands or skills for Claude Code, Grok Build and Codex.
