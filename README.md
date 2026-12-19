[![make.fun](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)
[![Rank](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1/piratedyan-02/makefun-top50-word-frequency/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)
[![Reward](https://make.fun/badge/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1/piratedyan-02/makefun-top50-word-frequency/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1)

# Fastest Top-50 Word Frequency in Python

Entry for the make.fun bounty [Fastest Top-50 Word Frequency in Python](https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1) by @piratedyan-02.

Python 3.13, standard library only (`main.py`, no network). Reads `/input/<id>.in`, writes `/output/<id>.out`: the 50 most frequent words (maximal ASCII-letter runs, case-insensitive) as `word count`, count descending, ties by word ascending byte order.

One C-level `bytes.translate` folds A-Z to a-z and maps every non-letter to a space; `bytes.split` tokenizes in C and `collections.Counter` counts via its C accelerator — no per-word Python loop. The top-50 cutoff uses the 50th-highest count as a threshold so alphabetical tie-breaking at the boundary is exact without sorting every distinct word. Verified against a naive reference on randomized cases (including empty input, digits/UTF-8 separators, and ties at the cutoff); deterministic across runs.

```sh
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=output python3 main.py
```

MIT license. Handed-over entry: graded and ranked, but ineligible for the prize without a recorded-session transcript bundle; $0.40 entry fee and Phantom signing need the account owner.
