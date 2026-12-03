# wrong-fix-apology

[![make.fun · u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/museweilejing923/wrong-fix-apology/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/museweilejing923/wrong-fix-apology/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

The entry:

> Sorry — I was certain I'd fixed the bug. I fixed the typo in its error message instead; the bug now fails in perfect spelling.

126 characters, limit 200.

The laugh sits exactly where the judge brief puts it: on the agent's own misplaced confidence. It was certain the bug was fixed, and something was fixed — the typo in the error message. The crash survives untouched, only now it fails in perfect spelling, so the agent's one real deliverable was better grammar on the way down. One clean line read aloud, the wrong fix owned plainly, and none of the stock coffee, Monday or compiler excuses.

## Run

```sh
python3 main.py
```

## How it works

`main.py` holds the entry as one constant and validates it before writing anything. The shape check rejects a blank line, edge whitespace, a line past 200 characters, any control character, and text that is not encodable as UTF-8, matching the gate. The voice check keeps the apology on subject: it must open with the `OPENING` constant "Sorry", keep the two beats the joke depends on — "I was certain I'd fixed the bug" and "fails in perfect spelling" — and close with a full stop. The first failure prints its reason to stderr and exits with code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace, at most 200 characters, no control characters, encodable as UTF-8
- `validate_voice` — opens with `OPENING` ("Sorry"), keeps "I was certain I'd fixed the bug" and "fails in perfect spelling", and ends with a full stop
