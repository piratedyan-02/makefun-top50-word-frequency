#!/usr/bin/env python3
"""Entry for make.fun bounty "Fastest Top-50 Word Frequency in Python"
(https://make.fun/bounty/u-zbgdsb-fastest-top-50-word-frequency-in-python-f143ebb1),
by @piratedyan-02.

Python 3.13, standard library only, no network. Reads the single case in
/input/<id>.in and writes /output/<id>.out (MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR honored when set).

A word is a maximal run of ASCII letters; counting is case-insensitive.
Output: the 50 most frequent words as `word count`, count descending,
ties by word ascending byte order; fewer than 50 distinct words: all.

Speed: one C-level bytes.translate folds A-Z to a-z and maps every
non-letter byte to a space, bytes.split tokenizes in C, and
collections.Counter counts with the C _count_elements accelerator.
No per-word Python loop on the hot path. Benchmarked locally faster
than lower()+regex findall on a ~14 MB text.
"""
import os
from collections import Counter
from pathlib import Path

# A-Z -> a-z, a-z kept, every other byte -> space (separator).
TABLE = bytes(
    c + 32 if 65 <= c <= 90 else c if 97 <= c <= 122 else 32 for c in range(256)
)


def main() -> None:
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for src in sorted(in_dir.glob("*.in")):
        data = src.read_bytes()
        counts = Counter(data.translate(TABLE).split()) if data else Counter()
        if len(counts) > 50:
            # Threshold = 50th-highest count; keep everything above it
            # plus the alphabetically first words tied at it, so the
            # tie-break at the cutoff is exact without sorting all words.
            threshold = sorted(counts.values(), reverse=True)[49]
            above = [(w, c) for w, c in counts.items() if c > threshold]
            tied = sorted(w for w, c in counts.items() if c == threshold)
            top = above + [(w, threshold) for w in tied[: 50 - len(above)]]
            top.sort(key=lambda kv: (-kv[1], kv[0]))
        else:
            top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        payload = b"".join(
            word + b" " + str(count).encode() + b"\n" for word, count in top
        )
        (out_dir / (src.stem + ".out")).write_bytes(payload)


if __name__ == "__main__":
    main()
