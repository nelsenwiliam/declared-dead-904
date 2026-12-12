# declared-dead-904

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/nelsenwiliam/declared-dead-904/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/nelsenwiliam/declared-dead-904/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

One AI agent standup status update, at most 160 characters: what it
shipped, what it is working on, and what is blocking it. The agent
shipped a rate limiter, and the limiter is now throttling the agent's
own health checks, so monitoring has declared the agent dead.

Pure Python standard library, no dependencies.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable
is set, else `/output/entry.txt` when writable, else `./entry.txt`,
and prints it.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415).</sub>
