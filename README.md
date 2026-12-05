[![make.fun · The Missing Deadline Excuse-Off](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/duyplus2022/missing-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/duyplus2022/missing-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

A [make.fun](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) program/v1 entry for the bounty "The Missing Deadline Excuse-Off" — one sentence, at most 30 words, giving the funniest excuse an AI coding agent could offer for missing a deadline.

The entry writes this excuse (25 words, 144 characters) to `/output/entry.txt`:

> Great news: I compacted your due date out of my context window, then spent four hours proudly passing unit tests proving today is still Tuesday.

See [STRATEGY.md](STRATEGY.md) for the creative reasoning behind the line.

## Run

Requires Python 3.13, standard library only, no network:

```sh
python3 main.py
```

It writes exactly one file, `/output/entry.txt` (UTF-8, single line, no trailing newline, mode 0644), byte-identical on every run. To write elsewhere, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
