# board-bringup-kit

What I use for the first power-on of a new board: a checklist, a log, and a small script
that checks measured power rails against their limits.

| File | Use |
| --- | --- |
| `CHECKLIST.md` | Print it or copy it into your project |
| `BRINGUP_LOG.md` | Log every finding; it becomes the Rev B change list |
| `rail_check.py` | Checks `rails.csv` and prints a Markdown report. Python 3, no packages needed |

```
python3 rail_check.py examples/rails.csv -o report.md
```

It exits with 1 when a rail is out of limits or looks shorted, so you can use it in a test script.

For low-voltage boards. Mains boards need isolation, protection and someone qualified.

Made by [Hossam Emad](https://hossam-emad.web.app). MIT licence.
