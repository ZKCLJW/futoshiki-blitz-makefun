import os
import sys
sys.setrecursionlimit(10000)

POP = [bin(i).count("1") for i in range(512)]
LOW = [0] * 12
HIGH = [0] * 12
for _v in range(12):
    LOW[_v] = (1 << (_v + 1)) - 2
    HIGH[_v] = ~((1 << (_v + 1)) - 1)


def solve_one(n, grid, edges):
    m = n * n
    full = (1 << (n + 1)) - 2
    start = [full] * m
    for i, v in enumerate(grid):
        if v:
            start[i] = 1 << v
    peers = []
    for r in range(n):
        for c in range(n):
            ps = []
            base = r * n
            for k in range(n):
                if k != c:
                    ps.append(base + k)
                if k != r:
                    ps.append(k * n + c)
            peers.append(ps)
    units = []
    for r in range(n):
        units.append([r * n + c for c in range(n)])
    for c in range(n):
        units.append([r * n + c for r in range(n)])

    def propagate(dom):
        changed = True
        while changed:
            changed = False
            for i in range(m):
                d = dom[i]
                if d == 0:
                    return None
                if d & (d - 1) == 0:
                    for p in peers[i]:
                        if dom[p] & d:
                            dom[p] &= ~d
                            if dom[p] == 0:
                                return None
                            changed = True
            for a, b in edges:
                da = dom[a]
                db = dom[b]
                max_b = db.bit_length() - 1
                min_a = (da & -da).bit_length() - 1
                na = da & LOW[max_b - 1] if max_b >= 2 else 0
                nb = db & HIGH[min_a]
                if na != da:
                    if na == 0:
                        return None
                    dom[a] = na
                    changed = True
                if nb != db:
                    if nb == 0:
                        return None
                    dom[b] = nb
                    changed = True
            for unit in units:
                seen = 0
                for i in unit:
                    d = dom[i]
                    if d & (d - 1) == 0:
                        if seen & d:
                            return None
                        seen |= d
                for v in range(1, n + 1):
                    bit = 1 << v
                    if seen & bit:
                        continue
                    place = -1
                    count = 0
                    for i in unit:
                        if dom[i] & bit:
                            count += 1
                            place = i
                            if count > 1:
                                break
                    if count == 0:
                        return None
                    if count == 1 and dom[place] != bit:
                        dom[place] = bit
                        changed = True
        return dom

    def search(dom):
        dom = propagate(dom)
        if dom is None:
            return None
        pick = -1
        pick_size = 99
        pick_degree = -1
        for i in range(m):
            size = POP[dom[i]]
            if size <= 1 or size > pick_size:
                continue
            degree = 0
            for p in peers[i]:
                if POP[dom[p]] > 1:
                    degree += 1
            if size < pick_size or degree > pick_degree:
                pick_size = size
                pick_degree = degree
                pick = i
        if pick < 0:
            return dom
        rest = dom[pick]
        while rest:
            bit = rest & -rest
            rest ^= bit
            nxt = dom[:]
            nxt[pick] = bit
            got = search(nxt)
            if got is not None:
                return got
        return None

    solved = search(start)
    return [solved[i].bit_length() - 1 for i in range(m)]


def render(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    total = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(total):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = nums[pos:pos + n * n]
        pos += n * n
        edges = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            edges.append((r1 * n + c1, r2 * n + c2))
        vals = solve_one(n, grid, edges)
        for r in range(n):
            out_lines.append(" ".join(map(str, vals[r * n:(r + 1) * n])))
    return "\n".join(out_lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(x for x in os.listdir(in_dir) if x.endswith(".in"))
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                text = fh.read().decode()
            result = render(text)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(render(sys.stdin.read()))


if __name__ == "__main__":
    main()
