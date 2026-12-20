# Fastest Run-Length Encoder

[![Competition](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Alim-14-code/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58-r1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=badge)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/Alim-14-code/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58-r1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=badge)

`main.py` (pure standard library, only `os`) reads the one line of
lowercase letters from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and
writes its run-length encoding to `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR`): `aaabbc` becomes `a3b2c1`.

The method is chosen from a cheap sample of the first 2,048 bytes, and
every path is exact:

- A single repeated letter in the sample is checked against the whole
  line with a C-speed `bytes.count`; a one-run line is answered
  directly, however long it is.
- A sample with no two adjacent letters equal is verified over the
  whole line with a big-integer XOR (`byte i of x ^ (x >> 8)` is zero
  exactly where two neighbours match), then encoded by interleaving
  the letters with `1`s through strided bytearray slice assignment,
  all in C.
- Everything else takes one Python pass over the bytes inside a
  function (local-variable speed), appending a precomputed
  letter+count fragment per run from a flat table for counts 0-19;
  longer runs are formatted directly. The trailing line feed flushes
  the last run, so no stripping copy is made on this path.
