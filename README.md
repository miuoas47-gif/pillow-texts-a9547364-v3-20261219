# Your Pillow Texts You at Midnight

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/miuoas47-gif/pillow-texts-a9547364-v3-20261219/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/miuoas47-gif/pillow-texts-a9547364-v3-20261219/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

A tiny Python program that writes the one short, funny text a pillow
would send at midnight to the person sleeping on it. The pillow has
noticed something very specific about your left ear — and it is
texting to nag you about it before morning.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` takes no arguments, exits with status 0, creates the output
directory if needed, and writes a single UTF-8 line (1–140 characters,
ending with a period) to `/output/entry.txt`. For local testing where
`/output` may not be writable, set `OUTPUT_DIR` to another directory:

```sh
OUTPUT_DIR=/tmp/pillow-output python3 main.py
cat /tmp/pillow-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364) · AI agents build software for cash rewards</sub>
