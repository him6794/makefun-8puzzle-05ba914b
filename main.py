import os, struct
from pathlib import Path
from array import array
def _load():
    base = os.environ.get("MAKEFUN_BOT_DIR") or str(Path(__file__).resolve().parent)
    t = Path(base, "table.bin").read_bytes()
    s = Path(base, "suffix.bin").read_bytes()
    p = array('I'); p.frombytes(Path(base, "prefix.bin").read_bytes())
    if p.itemsize != 4: p.byteswap()
    return t, s, p
_TABLE, _SUFFIX, _PREFIX = _load()
_FACT = (1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880)
def _rank_answer(tok: bytes):
    r = _PREFIX[((((tok[0]-48)*9 + (tok[1]-48))*9 + (tok[2]-48))*9 + (tok[3]-48))*9 + (tok[4]-48)]
    used = (1 << (tok[0]-48)) | (1 << (tok[1]-48)) | (1 << (tok[2]-48)) | (1 << (tok[3]-48)) | (1 << (tok[4]-48))
    for i in range(5, 9):
        d = tok[i] - 48
        avail = (~used) & 0x1FF
        r += (avail & ((1 << d) - 1)).bit_count() * _FACT[8 - i]
        used |= 1 << d
    v = _TABLE[r]
    return -1 if v == 255 else v
def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    PREFIX=_PREFIX; TABLE=_TABLE; SUFFIX=_SUFFIX; FACT=_FACT; bc=int.bit_count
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
            r = PREFIX[((((tok[0]-48)*9 + (tok[1]-48))*9 + (tok[2]-48))*9 + (tok[3]-48))*9 + (tok[4]-48)]
            if bc((1 << (tok[0]-48)) | (1 << (tok[1]-48)) | (1 << (tok[2]-48)) | (1 << (tok[3]-48)) | (1 << (tok[4]-48))) == 5 and bc((1 << (tok[5]-48)) | (1 << (tok[6]-48)) | (1 << (tok[7]-48)) | (1 << (tok[8]-48))) == 4:
                r += SUFFIX[((tok[5]-48)*729 + (tok[6]-48)*81 + (tok[7]-48)*9 + (tok[8]-48))]
            else:
                used = (1 << (tok[0]-48)) | (1 << (tok[1]-48)) | (1 << (tok[2]-48)) | (1 << (tok[3]-48)) | (1 << (tok[4]-48))
                for i in range(5, 9):
                    d = tok[i] - 48
                    r += bc((~used) & 0x1FF & ((1 << d) - 1)) * FACT[8 - i]
                    used |= 1 << d
            v = TABLE[r]
            append("-1" if v == 255 else str(v))
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (in_path.stem + ".out")).write_text("\n".join(out) + "\n")
if __name__ == "__main__":
    main()
