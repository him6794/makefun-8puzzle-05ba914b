import os
from pathlib import Path

_FACT = (1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880)

def _load_table():
    base = os.environ.get("MAKEFUN_BOT_DIR") or str(Path(__file__).resolve().parent)
    return Path(base, "table.bin").read_bytes()

_TABLE = _load_table()

def _rank_answer(tok: bytes):
    # Lehmer rank of permutation of 0..8; table[rank] = distance or 255
    r = 0
    used = 0
    for i in range(9):
        d = tok[i] - 48
        avail = (~used) & 0x1FF
        r += (avail & ((1 << d) - 1)).bit_count() * _FACT[8 - i]
        used |= 1 << d
    v = _TABLE[r]
    return -1 if v == 255 else v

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
        for tok in tokens[1:1 + t]:
            if len(tok) != 9:
                append("-1")
                continue
            append(str(_rank_answer(tok)))
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (in_path.stem + ".out")).write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
