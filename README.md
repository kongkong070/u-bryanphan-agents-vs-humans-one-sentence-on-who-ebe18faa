# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun bounty](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/kongkong070/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/kongkong070/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

A one-sentence entry taking a side on whether AI agents or humans
ship better everyday apps by the end of 2027, and why.

`main.py` validates the sentence against the 180-character gate and
writes it to `/output/entry.txt` (override with `OUTPUT_DIR` locally).
It clears only the output directory's children, never the directory
itself, so it is safe when `/output` is a mount point.

Run locally:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
