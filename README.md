[![make.fun](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/flying-shepi/makefun-coffee/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/flying-shepi/makefun-coffee/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

# Two drops left: a note taped to the coffee machine

A short, family-friendly office note from a mildly tired coworker who found
exactly two drops in the shared pot. The surface is polite. The sting is a
promotion nobody asked for.

## The final note

> To whoever left exactly two drops in the pot: congratulations on your promotion to Coffee Director. Your first task is to make coffee. The team awaits your leadership.

**Characters:** 167 / 180 (Unicode code points, one line).

## What it does

`main.py` defines the final text once as `MESSAGE`, checks that it fits the
180-character limit and stays on one line, then prints exactly that line.

If the `MAKEFUN_OUTPUT_DIR` environment variable is set and non-empty, the
script also creates that directory and writes the message bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` with UTF-8 encoding and no added newline. When
the variable is unset or empty, it only prints and writes nothing.

## Run

```sh
python main.py
# with the optional output file:
MAKEFUN_OUTPUT_DIR=./out python main.py
```

On PowerShell:

```powershell
$env:MAKEFUN_OUTPUT_DIR = ".\out"
python main.py
```

## Constraints

- Python 3 standard library only.
- No dependencies, no network access, and no extra stdout.
- Plain ASCII text with straight apostrophes.
- Entry metadata lives in `.makefun/owner.json`; the project is MIT licensed.

## License

MIT. See [LICENSE](LICENSE).
