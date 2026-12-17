import os

TRANS = bytes.maketrans(b"#\n.SE", b"00111")


def solve_flat(block, width, stride, start, goal):
    pad = b"#" * stride
    grid = bytearray(pad + block + b"\n" + pad)
    start += stride
    goal += stride
    grid[start] = 1
    grid[goal] = 2
    cur_s = [start]
    cur_e = [goal]
    dist_s = 0
    dist_e = 0
    while cur_s and cur_e:
        if len(cur_s) <= len(cur_e):
            dist_s += 1
            nxt = []
            append = nxt.append
            for u in cur_s:
                v = u - 1
                c = grid[v]
                if c == 46:
                    grid[v] = 1
                    append(v)
                elif c == 2:
                    return dist_s + dist_e
                v = u + 1
                c = grid[v]
                if c == 46:
                    grid[v] = 1
                    append(v)
                elif c == 2:
                    return dist_s + dist_e
                v = u - stride
                c = grid[v]
                if c == 46:
                    grid[v] = 1
                    append(v)
                elif c == 2:
                    return dist_s + dist_e
                v = u + stride
                c = grid[v]
                if c == 46:
                    grid[v] = 1
                    append(v)
                elif c == 2:
                    return dist_s + dist_e
            cur_s = nxt
        else:
            dist_e += 1
            nxt = []
            append = nxt.append
            for u in cur_e:
                v = u - 1
                c = grid[v]
                if c == 46:
                    grid[v] = 2
                    append(v)
                elif c == 1:
                    return dist_s + dist_e
                v = u + 1
                c = grid[v]
                if c == 46:
                    grid[v] = 2
                    append(v)
                elif c == 1:
                    return dist_s + dist_e
                v = u - stride
                c = grid[v]
                if c == 46:
                    grid[v] = 2
                    append(v)
                elif c == 1:
                    return dist_s + dist_e
                v = u + stride
                c = grid[v]
                if c == 46:
                    grid[v] = 2
                    append(v)
                elif c == 1:
                    return dist_s + dist_e
            cur_e = nxt
    return -1


def solve_bits(block, stride, start, goal):
    mask = int(block.translate(TRANS), 2)
    size = len(block)
    cur = 1 << (size - 1 - start)
    goal_bit = 1 << (size - 1 - goal)
    prev = 0
    dist = 0
    while cur:
        nxt = ((cur << 1) | (cur >> 1) | (cur << stride) | (cur >> stride)) & mask
        nxt ^= nxt & prev
        prev, cur = cur, nxt
        dist += 1
        if cur & goal_bit:
            return dist
    return -1


def solve(block):
    nl = block.find(b"\n")
    width = len(block) if nl < 0 else nl
    if width == 0:
        return -1
    stride = width + 1
    start = block.find(b"S")
    goal = block.find(b"E")
    if start < 0 or goal < 0:
        return -1
    manhattan = abs(start // stride - goal // stride) + abs(
        start % stride - goal % stride
    )
    if manhattan == 1:
        return 1
    if b"#" not in block:
        return manhattan
    height = (len(block) + 1) // stride
    cells = width * height
    walls = block.count(b"#")
    # Bit-parallel waves win on small grids and on large open grids
    # (measured on the practice pack); the flat bidirectional BFS
    # wins on wall-dense or long-corridor mazes.
    if cells < 1000 or (cells > 30000 and walls * 4 < cells):
        return solve_bits(block, stride, start, goal)
    return solve_flat(block, width, stride, start, goal)


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
    else:
        import sys

        data = sys.stdin.buffer.read()
        name = None
    if b"\r" in data:
        data = data.replace(b"\r", b"")
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        block = block.strip(b"\n")
        if block:
            answers.append(str(solve(block)))
    out = ("\n".join(answers) + "\n").encode() if answers else b""
    if name:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as fh:
            fh.write(out)
    else:
        import sys

        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
