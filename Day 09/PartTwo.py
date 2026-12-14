import time

FILENAME = "./input.txt"

PIPES = {'|': 'ns', '-': 'ew', 'F': 'es', '7': 'sw', 'L': 'ne', 'J': 'nw'}
OPP = {'n': 's', 's': 'n', 'e': 'w', 'w': 'e'}
MOVE = {'n': (0, -1), 'e': (1, 0), 's': (0, 1), 'w': (-1, 0)}
COSTS = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}

def main():
    start = time.time()
    solve()
    end = time.time()
    print(f"Took: {round((end - start) * 10**3)}ms")

def solve():
    board, pathable = process_file()
    all_dots = [(x, y) for y in range(len(board)) for x in range(len(board[0])) if board[y][x] == '.']
    propagate_pipes(board, all_dots)

    flood = [[0] * len(board[0]) for _ in range(len(board))]
    visited = [[0] * len(board[0]) for _ in range(len(board))]
    
    pos, d = (1, 1), 'n'
    visited[1][1] = 1
    path = [pos]
    choices = []
    i = 0

    while len(path) < pathable:
        i += 1
        
        if i % 100 == 0:
            print(i, len(path))

        if not blocked_path(board, len(path), visited, pos, pathable, flood, i):
            path_len_before = len(path)
            choice = next_dot(board, path, visited, pos, d, pathable)
            if choice:
                npos, nd = choice
                if len(path) == pathable:
                    break
                pipes = available_pipes(board, npos, nd)
                if pipes:
                    pos, d = npos, nd
                    board[pos[1]][pos[0]] = pipes.pop(0)
                    prop = propagate_pipes(board, [(pos[0] + dx, pos[1] + dy) for dx, dy in MOVE.values()])
                    if prop is not None and not any(is_looped(board, c, pathable) for c in [pos] + prop):
                        choices.append((pipes, pos, d, prop, len(path)))
                        continue
                    choices.append((pipes, pos, d, prop or [], len(path)))
                else:
                    for vx, vy in path[path_len_before:]:
                        visited[vy][vx] = 0
                    del path[path_len_before:]

        while choices:
            pipes, pos, d, changed, plen = choices[-1]
            for cx, cy in changed:
                board[cy][cx] = '.'
            if pipes:
                board[pos[1]][pos[0]] = pipes.pop(0)
                for vx, vy in path[plen:]:
                    visited[vy][vx] = 0
                del path[plen:]
                prop = propagate_pipes(board, [(pos[0] + dx, pos[1] + dy) for dx, dy in MOVE.values()])
                if prop is not None and not any(is_looped(board, c, pathable) for c in [pos] + prop):
                    choices[-1] = (pipes, pos, d, prop, len(path))
                    break
                choices[-1] = (pipes, pos, d, prop or [], len(path))
            else:
                choices.pop()
                board[pos[1]][pos[0]] = '.'
                for vx, vy in path[plen - 1:]:
                    visited[vy][vx] = 0
                del path[plen - 1:]

    total_cost = sum(
        COSTS[board[y][x]] * (1 + (y - 1) + (x - 1) * 1000)
        for y in range(1, len(board) - 1)
        for x in range(1, len(board[0]) - 1)
    )
    print(f"Cost: {total_cost} | Steps: {i}")

def step_dir(pipe, incoming_dir):
    entry_side = OPP[incoming_dir]
    openings = PIPES.get(pipe, '')
    if entry_side not in openings:
        return None
    return openings[0] if openings[1] == entry_side else openings[1]

def process_file():
    with open(FILENAME, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
    w, h = len(lines[0]) + 2, len(lines) + 2
    board = [['#'] * w for _ in range(h)]
    pathable = 0
    for y, line in enumerate(lines, 1):
        for x, c in enumerate(line, 1):
            board[y][x] = c
            pathable += (c != '#')
    return board, pathable

def propagate_pipes(board, seeds):
    queue = list(seeds)
    completed = []
    while queue:
        cx, cy = queue.pop()
        if board[cy][cx] != '.':
            continue
        
        forced, possible = [], []
        for d, (dx, dy) in MOVE.items():
            adj = board[cy + dy][cx + dx]
            if adj == '.':
                possible.append(d)
            elif adj != '#' and OPP[d] in PIPES[adj]:
                forced.append(d)
                possible.append(d)

        if len(forced) > 2 or len(possible) < 2:
            for fx, fy in completed:
                board[fy][fx] = '.'
            return None

        target = forced if len(forced) == 2 else (possible if len(possible) == 2 else None)
        if target:
            target_set = set(target)
            for p, sides in PIPES.items():
                if set(sides) == target_set:
                    board[cy][cx] = p
                    completed.append((cx, cy))
                    queue.extend((cx + dx, cy + dy) for dx, dy in MOVE.values() if board[cy + dy][cx + dx] == '.')
                    break
    return completed

def is_looped(board, start_pos, pathable):
    x, y = start_pos
    pipe = board[y][x]
    if pipe not in PIPES:
        return False
    d = OPP[PIPES[pipe][0]]
    checked = set()
    while True:
        d = step_dir(board[y][x], d)
        if not d:
            return False
        dx, dy = MOVE[d]
        x, y = x + dx, y + dy
        if (x, y) in checked:
            return len(checked) < pathable
        checked.add((x, y))
        if board[y][x] == '.':
            return False

def blocked_path(board, path_len, visited, pos, pathable, flood, fid):
    x, y = pos
    start = None
    for dx, dy in MOVE.values():
        nx, ny = x + dx, y + dy
        if board[ny][nx] != '#' and not visited[ny][nx]:
            start = (nx, ny)
            break
    if not start:
        return path_len < pathable

    stack = [start]
    flood[start[1]][start[0]] = fid
    count = 1

    while stack:
        cx, cy = stack.pop()
        for dx, dy in MOVE.values():
            nx, ny = cx + dx, cy + dy
            if flood[ny][nx] != fid and board[ny][nx] != '#' and not visited[ny][nx]:
                flood[ny][nx] = fid
                count += 1
                stack.append((nx, ny))

    return pathable != count + path_len

def next_dot(board, path, visited, pos, d, pathable):
    x, y = pos
    added = []
    while True:
        d = step_dir(board[y][x], d)
        if not d:
            for vx, vy in added:
                visited[vy][vx] = 0
            return None
        dx, dy = MOVE[d]
        x, y = x + dx, y + dy
        if visited[y][x]:
            if (x, y) == path[0] and len(path) + len(added) == pathable:
                path.extend(added)
                return (x, y), d
            for vx, vy in added:
                visited[vy][vx] = 0
            return None
        added.append((x, y))
        visited[y][x] = 1
        if board[y][x] == '.':
            path.extend(added)
            return (x, y), d

def available_pipes(board, pos, d):
    x, y = pos
    out = []
    for nd, (dx, dy) in MOVE.items():
        if nd == OPP[d]:
            continue
        adj = board[y + dy][x + dx]
        if adj == '#':
            continue
        pipe = next((p for p in PIPES if step_dir(p, d) == nd), None)
        if adj == '.':
            out.append(pipe)
        elif OPP[nd] in PIPES[adj]:
            return [pipe]
    return out

if __name__ == "__main__":
    main()
