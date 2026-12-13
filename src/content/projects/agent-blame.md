---
title: 'agent-blame: Git Blame for Coding Agents'
slug: agent-blame
year: 2026
summary: 'Terminal UI that lays out every prompt, file read, edit, command and commit a coding agent made, with its reasoning attached. Proof of concept, written in Go.'
github: https://github.com/willvernon/agent-blame
homepage: ''
order: 2
---

After long sessions with a coding agent, I wanted an easier way to read back what it actually did: one linear map of every change, paired with the prompt that led to it and a line with the agent's reasoning for why it made it. Git doesn't give you that. It only sees the commits, not the prompts, the files the agent read first, or the tests it ran. agent-blame is my proof of concept for it.

Run it at the root of a repo and it draws the agent's work as a tree rooted at `main`: branches, then the prompts on each branch, then every read, edit, command and commit under the prompt that caused it. Each edit carries the agent's own explanation. Leave the cursor on the last row and the tree follows the agent live.

```
◎          main    6a8f3f9  docs: add AGENTS.md project brief
├─⬢      ▾ pr      rate-limit                                 open  14:01
┆ ◆─╮    ▾ prompt  tests are failing, fix it         2 edits, a1f3c9e  14:06
┆ │ ▸    ▸ run     Run the test suite                       failed  14:06
┆ │ ●──  ▾ edit    src/middleware/rate_limit.py              +5 -2  14:07
┆ │ │      why     Tests need a clean limiter per case.
┆ ■─╯      commit  a1f3c9e  reset limiter state in tests            14:08
```

## How it works

- **No setup to read history.** Claude Code already writes a transcript of every session, so agent-blame reads those directly and works on past sessions right away. Optional hooks add the two things transcripts don't have: where `HEAD` was at each step, and whether each command passed or failed.
- **One event format for every source.** Transcripts and hooks both turn into the same event type, with an id taken from the source. When the same tool call shows up in a transcript and in a hook, it gets the same id, so the two merge instead of appearing twice. Importing a session again changes nothing.
- **Joined with git.** The graph puts each prompt on its branch and ties each edit to the commit it ended up in.
- **Testable layout.** The layout code doesn't know about the terminal. It produces plain lines of text that a theme colors afterward, so every screen can be checked against a saved text file in the tests.

Supporting another agent means writing one adapter that turns its logs into events. The UI doesn't change. Claude Code is supported today; OpenCode is planned.

## Privacy

Everything is stored in `.git/agent-blame/`, inside the git folder, so it's never committed or pushed. Nothing goes over the network. The agent's private reasoning is never saved, and command output is cut down before it's stored.

## Stack

Go, [Bubble Tea](https://github.com/charmbracelet/bubbletea) and Lip Gloss for the terminal UI, and the git CLI. Diffs open in [Leaf](https://github.com/DeepanshuMishraa/leaf) or your pager.
