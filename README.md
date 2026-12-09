# The Funniest Thing Your Phone Would Say

[![Competition](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/hilmadenada/phone-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/hilmadenada/phone-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the make.fun bounty **The Funniest Thing Your Phone Would Say**: one
line, in the phone's own voice — a phone at 1% battery that has watched its
owner doomscroll until 3 a.m. and has simply given up.

> I have 1% battery and honestly, after watching you scroll until 3 a.m., I deserve to die.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (creating `/output` if needed). The
program is deterministic — no network, no randomness — and self-checks the
gate (UTF-8, 1–200 characters, not only whitespace, a single line) before
writing, then verifies the file content afterwards.
