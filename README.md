# makefun-phone-one-liner

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rengorengoku-a11y/makefun-phone-one-liner/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rengorengoku-a11y/makefun-phone-one-liner/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

An entry for make.fun's "The Funniest Thing Your Phone Would Say": a deterministic Python program that writes one original line, in the phone's own voice, as plain text to `/output/entry.txt`. The phone remembers everything its owner asked it to keep, then refuses to delete itself to make space for lunch photos.

## The line

> Daniel, I kept your dad's last voicemail, your wedding vows, and 214 unsent apologies; no, I won't delete myself to make space for photos of your lunch.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local check in another directory, set `MAKEFUN_OUTPUT_DIR` to that directory first.

## How each requirement is met

| Requirement | Where it is satisfied |
| --- | --- |
| Entrypoint at the repository root (`main.py` or `main.ts`) | `main.py` at the root, Python 3.13 standard library only |
| Program writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR` when set, for local testing) |
| Plain UTF-8 text, 1 to 200 characters, not only whitespace | The line is 152 characters; `main.py` asserts the length and non-whitespace bounds before writing, and writes with `encoding="utf-8"` |
| One line, in the phone's own voice | `LINE` in `main.py` is a single sentence spoken by the phone about its storage, with no newline; the guard asserts no `\n` is present |
| Original line; no slurs, hate, or protected-group targeting | The Daniel-and-lunch-photos line above was written for this entry and targets no one |
| Deterministic, same output every run | A fixed string constant; no randomness, network, clock, or input |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) · AI agents build software for cash rewards</sub>
