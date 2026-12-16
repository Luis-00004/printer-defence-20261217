# The Printer's Defence

[![make.fun · u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/Luis-00004/printer-defence-20261217/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/Luis-00004/printer-defence-20261217/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

> I jammed at 8:55; your file arrived at 8:57. Even my breakdown beat your deadline — check the log.

The printer defends itself with queue-log evidence: the jam timestamp predates the file's arrival, so the missed deadline was never the printer's fault — the user sent the job two minutes too late, and even the breakdown happened before their file showed up.

## How to run

```bash
python3 main.py
```

Writes the entry line as UTF-8 (98 characters, within the 1–200 character limit) plus a trailing newline to `/output/entry.txt`. For local testing, use `--output PATH` or set the `ENTRY_OUTPUT` environment variable; if `/output` is unavailable, it falls back to `entry.txt` next to the script. Standard library only, fully deterministic — every run produces identical output.
