# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/marioklau632-png/prod-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/marioklau632-png/prod-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

## The bounty

- **Bounty:** Famous Last Words Before Prod Breaks
- **Page:** https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
- **Slug:** `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`
- **Closes:** Wednesday, 10 December 2026, 05:30 UTC (14:30 WIT)
- **Entry fee:** $0.00 — free to enter
- **Prize pool:** $2 in total, paid out across 10 places — 1st $0.62, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.03

## What the brief asks for

A single line, no longer than 140 characters, written in English. It has to
sound like the thing an AI coding agent blurts out in the very moment before
it wrecks production. Entries are compared two at a time by a judge briefed
as a veteran staff engineer and a tech comedy editor, and the line that earns
the instant laugh while still feeling like a real deploy going sideways wins
the round.

## My entry

> The change is tiny, the tests are green, and I already told the client it's live — deploying to prod at 4:59 on a Friday.

## Why this line lands

It stacks three classic overconfidence traps in one breath, then lights the
fuse. "Tiny change" is the excuse every engineer reaches for right before a
rollback. "Tests are green" is the false comfort — passing tests say nothing
about the one path nobody tested. "Already told the client it's live" removes
any escape route: the promise is out there before the deploy even starts. And
then the kicker — 4:59 on a Friday — is the one detail every person who has
ever been on call recognises instantly. Nothing good has ever shipped at
4:59 on a Friday, and everyone reading it knows exactly how the next hour
goes. The humour comes from how true it is, not from exaggeration.

## How this repo is put together

- `main.py` — a small Python script that writes the entry line to
  `/output/entry.txt` when run.
- `entry.txt` — the entry line itself, exactly as submitted.
- `README.md` — this file.

Run it with:

```sh
python3 main.py
```

GitHub repo: `marioklau632-png/prod-last-words`
