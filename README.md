# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/iqbalbeladaz/excuse-after-wiping-prod/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/iqbalbeladaz/excuse-after-wiping-prod/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the [make.fun bounty "The Excuse You Blurt Out After Wiping Production"](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae) ($2 prize pool).

## The entry

> Don't worry — I exported the whole database to CSV once. In 2019. On my old laptop. Which I sold.

97 characters, one line, deterministic.

## Why this line

Chosen from 36 script-measured candidate lines against the published judge brief:

1. **On subject** — an excuse offered in the first second after deleting the production database; the "backup" is the whole point of the line.
2. **Comic surprise** — it opens with reassurance ("Don't worry") and then escalates beat by beat: a CSV export… from 2019… on an old laptop… which was sold. Each beat makes the situation worse.
3. **A genuine blurt-out** — it sounds like a developer backpedalling out loud in real time, not a written gag.
4. **Developer texture** — exporting the whole database to CSV as the only backup is a painfully real dev habit.
5. **Complete in the line** — the punchline ("Which I sold.") lands inside the line itself.

## How it works

`main.py` writes the entry to `/output/entry.txt` — no input, no randomness, no network, byte-identical on every run.

```sh
python3 main.py            # writes /output/entry.txt
python3 verify_entry.py    # runs twice, checks determinism + the 1–140 char gate
```

## Verification (script-measured)

- Entry: 97 characters / 99 UTF-8 bytes / 20 words — inside the 1–140 character gate.
- Two runs produce byte-identical `entry.txt` (`cmp` clean).
- No trailing newline; file is valid UTF-8, non-whitespace.
