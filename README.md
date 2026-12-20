# Fastest Run-Length Encoder

[![Competition](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Alim-14-code/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58-r1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Alim-14-code/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58-r1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=badge)

Reads the first `.in` file from `MAKEFUN_INPUT_DIR` (default `/input`),
run-length encodes its single lowercase line (each maximal run becomes the
letter followed by its decimal length, e.g. `aaab` -> `a3b1`), and writes
the result plus a newline to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`). Pure Python standard library.

## Method

Hybrid, chosen from a 2048-byte sample of the line:

1. **Single run** — if the sample is one repeated byte and a C-speed
   `bytes.count` confirms the whole line is that byte, the answer is just
   the letter plus the line length.
2. **No equal neighbours** — viewing the line as a little-endian big
   integer `x`, byte `i` of `x ^ (x >> 8)` is `data[i] ^ data[i+1]`, so a
   zero byte marks equal neighbours. If the sample and then the whole line
   verify clean, every run has length 1 and the output is the letters
   interleaved with `1` via strided `bytearray` slices.
3. **General case** — one pass over the bytes tracking the current run,
   flushing precomputed `letter+count` fragments from a flat table for
   counts below 20 (longer runs are formatted directly), then a single
   `join`.

The trailing newline is handled without copying the input: its length is
trimmed arithmetically for the fast paths, and in the general loop it
simply flushes the final run.
