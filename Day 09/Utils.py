PRETTY_CONVERSION = {
    '#': '#',
    '.': '.',
    '|': '║',
    '-': '═',
    'F': '╔',
    '7': '╗',
    'L': '╚',
    'J': '╝'
}

DIRECTION_CHANGE = {
    '|': {
        'n': 'n',
        's': 's'
    },
    '-': {
        'e': 'e',
        'w': 'w'
    },
    'F': {
        'n': 'e',
        'w': 's'
    },
    '7': {
        'n': 'w',
        'e': 's'
    },
    'L': {
        's': 'e',
        'w': 'n'
    },
    'J': {
        'e': 'n',
        's': 'w'
    }
}
DIRECTION_MOVEMENT = {
    'n': (0, -1),
    'e': (1, 0),
    's': (0, 1),
    'w': (-1, 0)
}
ORTHODIAGONAL_MOVEMENT = {
    'n': (0, -1),
    'ne': (1, -1),
    'e': (1, 0),
    'se': (1, 1),
    's': (0, 1),
    'sw': (-1, 1),
    'w': (-1, 0),
    'nw': (-1, -1),
}
DIRECTIONS = {
    'n': 's',
    's': 'n',
    'e': 'w',
    'w': 'e'
}
COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}

def next_dot(board: list, path: list, visited: list, pos: tuple, dir: str):
    x, y = pos
    while True:
        cell = board[y][x]
        if cell not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[cell]:
            break

        dir = DIRECTION_CHANGE[cell][dir]
        x += DIRECTION_MOVEMENT[dir][0]
        y += DIRECTION_MOVEMENT[dir][1]

        if visited[y][x]:
            return ((x, y), dir)

        path.append((x, y))
        visited[y][x] = 1

        if board[y][x] == '.':
            return ((x, y), dir)
    return None

def is_looped(board: dict, pos: tuple, pathable: int):
    x, y = pos
    dir = list(DIRECTION_CHANGE[board[y][x]].values())[0]
    checked = set()
    
    while True:

        if board[y][x] not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[board[y][x]]:
            break

        dir = DIRECTION_CHANGE[board[y][x]][dir]
        x += DIRECTION_MOVEMENT[dir][0]
        y += DIRECTION_MOVEMENT[dir][1]
        pos = (x, y)
        
        if pos in checked and len(checked) < pathable:
            return True

        checked.add(pos)

        if board[y][x] == '.':
            return False
    return None

def available_pipes(board: dict, position: tuple, dir: str):
    x, y = position
    out = []
    neighbours = {
        'n': board[y-1][x],
        'e': board[y][x+1],
        's': board[y+1][x],
        'w': board[y][x-1],
    }

    for neighbour_direction in neighbours:
        pipe = neighbours[neighbour_direction]

        if neighbour_direction == DIRECTIONS[dir] or pipe == '#':
            continue

        if pipe == '.':
            for d in DIRECTION_CHANGE:
                if dir in DIRECTION_CHANGE[d] and DIRECTION_CHANGE[d][dir] == neighbour_direction:
                    out.append(d)
                    break
            continue

        if neighbour_direction in DIRECTION_CHANGE[pipe]:
            for d in DIRECTION_CHANGE:
                if dir in DIRECTION_CHANGE[d] and DIRECTION_CHANGE[d][dir] == neighbour_direction:
                    return [d]

    return out

def blocked_path(board: dict, path: list, position: tuple, flood: list, flood_id: int):
    to_fill = []
    x, y = position
    count = 0
    path_set = set(path)

    flood[x][y] = flood_id
    
    for dx, dy in DIRECTION_MOVEMENT.values():
        nx, ny = x + dx, y + dy
        if board[y][x] == '#' or (nx, ny) in path_set:
            to_fill = [position]
            break

    while to_fill:
        cx, cy = to_fill.pop()

        if count > 100:
            return False

        for dx, dy in DIRECTION_MOVEMENT.values():
            nx, ny = cx + dx, cy + dy

            if flood[nx][ny] == flood_id or board[y][x] == '#' or (nx, ny) in path_set:
                continue
            
            flood[nx][ny] = flood_id
            count += 1
            to_fill.append((nx, ny))

    print_board(board, path, flood, flood_id)
    return board['pathable'] != count + len(path_set)

def propagate_mandatory_pipes(board: list, position: tuple):
    x, y = position
    to_fill = []
    filled = []

    for dx, dy in DIRECTION_MOVEMENT.values():
        nx, ny = x + dx, y + dy
        if board[ny][nx] == '.':
            to_fill.append((nx, ny))

    while to_fill:
        cx, cy = to_fill.pop()

        if board[cy][cx] != '.':
            continue

        pipe_connections = []
        all_connections = []

        neighbours = {
            'n': board[cy - 1][cx],
            'e': board[cy][cx + 1],
            's': board[cy + 1][cx],
            'w': board[cy][cx - 1],
        }

        for d in DIRECTIONS:
            if neighbours[d] == '#':
                continue
            if neighbours[d] == '.':
                all_connections.append(d)
            elif d in DIRECTION_CHANGE[neighbours[d]]:
                pipe_connections.append(d)
                all_connections.append(d)

        if len(pipe_connections) == 2:
            for d in DIRECTION_CHANGE:
                if len(set(DIRECTION_CHANGE[d].values()) & set(pipe_connections)) == 2:
                    board[cy][cx] = d
                    filled.append((cx, cy))
                    for dx, dy in DIRECTION_MOVEMENT.values():
                        if board[cy + dy][cx + dx] == '.':
                            to_fill.append((cx + dx, cy + dy))
                    break
        elif len(all_connections) == 2:
            for d in DIRECTION_CHANGE:
                if len(set(DIRECTION_CHANGE[d].values()) & set(all_connections)) == 2:
                    board[cy][cx] = d
                    filled.append((cx, cy))
                    for dx, dy in DIRECTION_MOVEMENT.values():
                        if board[cy + dy][cx + dx] == '.':
                            to_fill.append((cx + dx, cy + dy))
                    break

    return filled

def process_file(file: str):
    lines = [line.strip() for line in file if line.strip()]
    pathable = 0
    board = []
    
    W = len(lines[0]) + 2
    H = len(lines) + 2
    board = [['#'] * W for _ in range(H)]
    pathable = 0
        
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            board[y+1][x+1] = c
            if c != '#':
                pathable += 1
    return board, pathable

def print_board(board: list, path: list=[], flood: list=[], flood_id: int=-1):
    print("x ", end='')
    for x in range(len(board[0])):
        print(f"{str(x):{' '}<2} ", end='')
    print()
    for y in range(len(board)):
        print(f"{str(y)[-1]} ", end='')
        for x in range(len(board[0])):
            ch = PRETTY_CONVERSION[board[y][x]] if (x, y) in path else board[y][x]
            if flood and flood[y][x] == flood_id:
                ch = 'X'
            print(f"{ch}  ", end='')
        print()
    print('=' * 37)
    
def part_one(board: list):
    while True:
        old_board = [row[:] for row in board]
        for y in range(len(board)):
            for x in range(len(board[0])):
                if board[y][x] != '.':
                    continue

                pipe_connections = []
                all_connections = []

                neighbours = {
                    'n': board[y-1][x],
                    'e': board[y][x+1],
                    's': board[y+1][x],
                    'w': board[y][x-1],
                }

                for d in DIRECTIONS:
                    if neighbours[d] == '#':
                        continue
                    if neighbours[d] == '.':
                        all_connections.append(d)
                    elif d in DIRECTION_CHANGE[neighbours[d]]:
                        pipe_connections.append(d)
                        all_connections.append(d)

                if len(pipe_connections) == 2:
                    for d in DIRECTION_CHANGE:
                        if len(set(DIRECTION_CHANGE[d].values()) & set(pipe_connections)) == 2:
                            board[y][x] = d
                            break
                elif len(all_connections) == 2:
                    for d in DIRECTION_CHANGE:
                        if len(set(DIRECTION_CHANGE[d].values()) & set(all_connections)) == 2:
                            board[y][x] = d
                            break
        if old_board == board:
            break
    return board

def cost(board: list):
    total = 0
    for y in range(1, len(board) - 1):
        for x in range(1, len(board[0]) - 1):
            total += COSTS[board[y][x]] * (1 + (y - 1) + (x - 1) * 1000)
    return total