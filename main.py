import os
from collections import deque
from pathlib import Path

_GOAL = bytes([1, 2, 3, 4, 5, 6, 7, 8, 0])
_NEIGH = {0: (1, 3), 1: (0, 2, 4), 2: (1, 5), 3: (0, 4, 6), 4: (1, 3, 5, 7),
          5: (2, 4, 8), 6: (3, 7), 7: (4, 6, 8), 8: (5, 7)}


_POW9 = [9 ** i for i in range(9)]
_ND = {z: tuple((nb, _POW9[z] - _POW9[nb], _POW9[nb]) for nb in nbs) for z, nbs in _NEIGH.items()}

def _pack(tok):
    code = 0
    for i, b in enumerate(tok):
        code += (b - 48) * _POW9[i]
    return code

def _build_dist():
    """BFS from the goal over all 181,440 reachable boards (~0.3s).
    States packed as base-9 ints (digit i = tile at cell i)."""
    goal_int = 0
    for i, b in enumerate(_GOAL):
        goal_int += b * _POW9[i]
    dist = {goal_int: 0}
    queue = deque([(goal_int, 8)])
    _nd = _ND
    d = 0
    while queue:
        for _ in range(len(queue)):
            state, zero = queue.popleft()
            for nb, delta, pw in _nd[zero]:
                n_digit = (state // pw) % 9
                nxt = state + n_digit * delta
                if nxt not in dist:
                    dist[nxt] = d + 1
                    queue.append((nxt, nb))
        d += 1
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
            append(str(dist.get(_pack(tok), -1)))
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (in_path.stem + ".out")).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
