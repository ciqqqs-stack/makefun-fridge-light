# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/ciqqqs-stack/makefun-fridge-light/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/ciqqqs-stack/makefun-fridge-light/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

One funny line spoken by the fridge light at 3 a.m., while someone eats a named leftover at the open door:

> Door open, 3 a.m.: you're eating your sister's birthday cake 'to even the slice'; you'll blame Dad at breakfast — I'm the only witness you shut in the dark.

## How the line is built

- **A concrete leftover:** not anonymous snacking, but your sister's birthday cake — somebody specific will notice in the morning.
- **The excuse made in the moment:** 'to even the slice', the classic levelling-off pretext that only ever makes the cake smaller.
- **Who gets blamed at breakfast:** Dad, named in advance as the scapegoat.
- **The turn on the last clause:** the fridge light is the only witness to all of it, and closing the door shuts that witness in the dark — the crime scene tidies itself away.

The line is 156 characters, inside the 160-character limit.

## Usage

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) writes the line plus a trailing newline to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` if it is not set, creating the directory if needed, and sets the file mode to `0644`.

## License

MIT — see [LICENSE](LICENSE).
