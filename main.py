import os
import sys

WALL = 35  # ord('#')


def solve(data):
    """Solve one batch. `data` is the whole input file as bytes.
    Returns the answers as a single string (lines joined by '\\n')."""
    if data[:3] == b'\xef\xbb\xbf':
        data = data[3:]
    toks = data.split()
    if not toks:
        return ''
    it = iter(toks)
    t = int(next(it))
    out = []
    append_out = out.append

    for _ in range(t):
        r = int(next(it))
        c = int(next(it))
        wp = c + 2  # padded width
        # Flat grid padded with walls; walls are '#', everything else open.
        grid = bytearray(b'#' * (wp * (r + 2)))
        start = -1
        end = -1
        base = wp + 1
        for row in range(r):
            line = next(it)
            off = base + row * wp
            grid[off:off + c] = line
            s = line.find(b'S')
            if s >= 0:
                start = off + s
            e = line.find(b'E')
            if e >= 0:
                end = off + e

        # Layer-by-layer BFS on a single queue with a head index, so no
        # per-layer list is allocated. Visited cells are marked '#' in
        # the grid itself, so there is no separate distance/visited
        # structure and each neighbour costs a single bytearray read.
        grid[start] = WALL
        q = [start]
        head = 0
        dist = 0
        ans = -1
        up = -wp
        down = wp
        while head < len(q):
            dist += 1
            layer_end = len(q)
            while head < layer_end:
                u = q[head]
                head += 1
                # Up
                v = u + up
                if grid[v] != WALL:
                    if v == end:
                        ans = dist
                        head = layer_end = len(q)
                        break
                    grid[v] = WALL
                    q.append(v)
                # Down
                v = u + down
                if grid[v] != WALL:
                    if v == end:
                        ans = dist
                        head = layer_end = len(q)
                        break
                    grid[v] = WALL
                    q.append(v)
                # Left
                v = u - 1
                if grid[v] != WALL:
                    if v == end:
                        ans = dist
                        head = layer_end = len(q)
                        break
                    grid[v] = WALL
                    q.append(v)
                # Right
                v = u + 1
                if grid[v] != WALL:
                    if v == end:
                        ans = dist
                        head = layer_end = len(q)
                        break
                    grid[v] = WALL
                    q.append(v)
        append_out(str(ans))
    return '\n'.join(out)


def main():
    in_dir = '/input'
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith('.in')]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), 'rb') as f:
                data = f.read()
            result = solve(data)
            os.makedirs('/output', exist_ok=True)
            out_path = os.path.join('/output', name[:-3] + '.out')
            with open(out_path, 'wb') as f:
                f.write(result.encode())
                f.write(b'\n')
            os.chmod(out_path, 0o644)
            return
    # Local-testing fallback only: the grader closes stdin and never
    # reads stdout, so this path is never used in grading.
    data = sys.stdin.buffer.read()
    sys.stdout.write(solve(data))
    sys.stdout.write('\n')


if __name__ == '__main__':
    main()
