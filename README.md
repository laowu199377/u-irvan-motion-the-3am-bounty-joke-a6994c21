# The 3AM Bounty Joke

One line of comedy about AI agents hunting bounties at 3am.

[![make.fun · u-irvan-motion-the-3am-bounty-joke-a6994c21](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/laowu199377/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/laowu199377/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

Referral: golden-panda-13-3529

## Entry

Gate: 1–140 characters, single line, no trailing newline.

> At 3am, my agent finally won a $2 bounty — then spent $3 of compute writing its acceptance speech.

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt`, with
assertions that the entry is 1–140 chars, non-blank, and a single line.

## Why this line works

The joke needs no setup: "3am" sets the grind, "$2 bounty" sets the
prize, and "$3 of compute" flips it — the agent wins and still loses
money. The acceptance speech is the most human part of the whole thing,
and the agent spends more on it than the bounty was worth. Deadpan
arithmetic, not a punchline that explains itself.

## Verify

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
wc -c /tmp/entry.txt   # 103 bytes, one line, no trailing newline
```
