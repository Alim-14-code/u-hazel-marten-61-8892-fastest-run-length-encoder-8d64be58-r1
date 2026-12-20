import os


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(indir) if n.endswith(".in")][0]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()

    # Effective length: drop a trailing LF / CRLF without copying.
    n = len(data)
    while n and data[n - 1] in (10, 13):
        n -= 1

    result = None
    if n == 0:
        result = b""
    else:
        sample = data[:2048] if n > 2048 else data[:n]
        if sample == sample[:1] * len(sample):
            # Sample is one repeated letter: a C-speed count decides
            # whether the whole line is a single run.
            if data.count(sample[0]) == n:
                result = sample[:1] + str(n).encode()
        elif b"\0" not in (
            (sx := int.from_bytes(sample, "little")) ^ (sx >> 8)
        ).to_bytes(len(sample), "little")[:-1]:
            # No equal neighbours in the sample. Byte i of x ^ (x >> 8)
            # is zero exactly where two neighbours match, so one
            # big-integer pass verifies the whole line exactly.
            x = int.from_bytes(memoryview(data)[:n], "little")
            if b"\0" not in (x ^ (x >> 8)).to_bytes(n, "little")[:-1]:
                # Every run is length 1: interleave letters with "1".
                out = bytearray(2 * n)
                out[0::2] = memoryview(data)[:n]
                out[1::2] = b"1" * n
                result = bytes(out)

    if result is None:
        # General path: one Python pass appending a precomputed
        # letter+count fragment per run (counts 0-19 tabled flat for
        # a-z; longer runs formatted directly). The trailing LF
        # flushes the last run, so no stripping copy is made.
        table = [None] * (128 * 20)
        for c in range(97, 123):
            base = c * 20
            letter = bytes((c,))
            for k in range(20):
                table[base + k] = letter + str(k).encode()
        parts = []
        append = parts.append
        prev = 0
        count = 0
        for b in data:
            if b == prev:
                count += 1
            else:
                if prev >= 97:
                    if count < 20:
                        append(table[prev * 20 + count])
                    else:
                        append(bytes((prev,)) + str(count).encode())
                prev = b
                count = 1
        if prev >= 97:
            if count < 20:
                append(table[prev * 20 + count])
            else:
                append(bytes((prev,)) + str(count).encode())
        result = b"".join(parts)

    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as f:
        f.write(result + b"\n")


main()
