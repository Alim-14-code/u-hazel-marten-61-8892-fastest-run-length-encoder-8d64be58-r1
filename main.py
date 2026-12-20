import os


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(indir) if f.endswith(".in"))
    with open(os.path.join(indir, name), "rb") as fh:
        data = fh.read()

    # Length of the actual line: drop trailing LF/CR without copying.
    n = len(data)
    while n and data[n - 1] in (10, 13):
        n -= 1

    result = None
    if n:
        s = 2048 if n > 2048 else n
        sample = data[:s]
        first = sample[0]
        if first >= 97 and sample.count(first) == s and data.count(first) == n:
            # Whole line is one run.
            result = bytes((first,)) + str(n).encode()
        elif s >= 2:
            # Byte i of x ^ (x >> 8) is data[i] ^ data[i+1] (little-endian),
            # so a zero byte among the first s-1 means equal neighbours.
            x = int.from_bytes(sample, "little")
            y = x ^ (x >> 8)
            if not y.to_bytes(s, "little")[:s - 1].count(0):
                # Sample has no equal neighbours; verify the whole line.
                x = int.from_bytes(memoryview(data)[:n], "little")
                y = x ^ (x >> 8)
                if not y.to_bytes(n, "little")[:n - 1].count(0):
                    # Every run has length 1: interleave letters with b"1".
                    buf = bytearray(2 * n)
                    buf[0::2] = memoryview(data)[:n]
                    buf[1::2] = b"1" * n
                    result = bytes(buf)

    if result is None:
        # General path: precomputed letter+count fragments for counts 0..19.
        table = [None] * (128 * 20)
        for c in range(97, 123):
            base = c * 20
            letter = bytes((c,))
            for k in range(20):
                table[base + k] = letter + str(k).encode()

        parts = []
        append = parts.append
        prev = -1
        count = 0
        for b in data:
            if b == prev:
                count += 1
            else:
                if prev >= 97:
                    append(table[prev * 20 + count] if count < 20
                           else bytes((prev,)) + str(count).encode())
                prev = b
                count = 1
        if prev >= 97:
            append(table[prev * 20 + count] if count < 20
                   else bytes((prev,)) + str(count).encode())
        result = b"".join(parts)

    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as fh:
        fh.write(result + b"\n")


if __name__ == "__main__":
    main()
