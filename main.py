import os
from collections import deque
from pathlib import Path

_GOAL = bytes([1, 2, 3, 4, 5, 6, 7, 8, 0])
_NEIGH = {0: (1, 3), 1: (0, 2, 4), 2: (1, 5), 3: (0, 4, 6), 4: (1, 3, 5, 7),
          5: (2, 4, 8), 6: (3, 7), 7: (4, 6, 8), 8: (5, 7)}


def _build_dist():
    """BFS from the goal over all 181,440 reachable boards (~0.3s)."""
    dist = {_GOAL: 0}
    queue = deque([_GOAL])
    while queue:
        state = queue.popleft()
        d = dist[state]
        zero = state.index(0)
        for nb in _NEIGH[zero]:
            lst = bytearray(state)
            lst[zero], lst[nb] = lst[nb], lst[zero]
            nxt = bytes(lst)
            if nxt not in dist:
                dist[nxt] = d + 1
                queue.append(nxt)
    return dist


_DIST = _build_dist()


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
        dist = _DIST
        for tok in tokens[1:1 + t]:
            if len(tok) != 9:
                append("-1")
                continue
            # tok is bytes of ASCII digits; map '0'..'8' to ints 0..8.
            board = bytes(b - 48 for b in tok)
            append(str(dist[board]) if board in dist else "-1")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (in_path.stem + ".out")).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
