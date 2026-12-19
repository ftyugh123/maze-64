import os


def solve_one(r, c, rows):
    w = c + 2
    grid = bytearray(b"#" * (w * (r + 2)))
    start = goal = -1
    for i, row in enumerate(rows):
        off = (i + 1) * w + 1
        grid[off:off + c] = row
        s = row.find(83)  # S
        if s >= 0:
            start = off + s
        e = row.find(69)  # E
        if e >= 0:
            goal = off + e
    dist = [-1] * len(grid)
    dist[start] = 0
    queue = [start]
    append = queue.append
    head = 0
    offsets = (-1, 1, -w, w)
    while head < len(queue):
        cur = queue[head]
        head += 1
        d = dist[cur] + 1
        for off in offsets:
            nb = cur + off
            if dist[nb] < 0 and grid[nb] != 35:  # not #
                if nb == goal:
                    return d
                dist[nb] = d
                append(nb)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in sorted(os.listdir(in_dir)) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        tokens = f.read().split()
    idx = 1
    out = []
    for _ in range(int(tokens[0])):
        r, c = int(tokens[idx]), int(tokens[idx + 1])
        idx += 2
        out.append(str(solve_one(r, c, tokens[idx:idx + r])))
        idx += r
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
