import base64
import os
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from distdata import DATA  # noqa: E402

_FACT = (40320, 5040, 720, 120, 24, 6, 2, 1, 1)  # FACT[8-i] for i=0..8

_TABLE = zlib.decompress(base64.b64decode(DATA))

def _rank(digits):
    r = 0
    used = 0
    for i, d in enumerate(digits):
        avail = (~used) & 0x1FF
        r += (avail & ((1 << d) - 1)).bit_count() * _FACT[i]
        used |= 1 << d
    return r

def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    for in_path in sorted(input_dir.glob("*.in")):
        tokens = in_path.read_bytes().split()
        if not tokens:
            continue
        t = int(tokens[0])
        out = []
        append = out.append
        table = _TABLE
        for tok in tokens[1:1 + t]:
            if len(tok) != 9:
                append("-1")
                continue
            # tok is bytes: iterating yields ints 48..57, subtract '0'.
            v = table[_rank(b - 48 for b in tok)]
            append(str(v) if v != 255 else "-1")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (in_path.stem + ".out")).write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
