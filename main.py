"""First-to-pass even-square sum.

Reads the single input file in $MAKEFUN_INPUT_DIR (default /input):
one line of space-separated integers, up to 500,000 of them, each up
to 1,000 digits. Writes the sum of the squares of the even integers
to $MAKEFUN_OUTPUT_DIR/<id>.out (default /output).

Parity is read from each token's last byte before any conversion:
digit bytes '0'..'9' are 48..57, so the last byte's low bit is the
number's parity (the sign, if any, is at the other end). Odd tokens
-- including huge ones -- are skipped without paying for int()
conversion; even tokens are converted exactly with Python's
big integers and squared.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    total = 0
    to_int = int
    for tok in data.split():
        if not tok[-1] & 1:
            x = to_int(tok)
            total += x * x

    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(str(total).encode() + b"\n")


if __name__ == "__main__":
    main()
