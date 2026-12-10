PRETTY_CONVERSION = {
    '#': '#',
    '.': '.',
    '|': '│',
    '-': '─',
    'F': '┌',
    '7': '┐',
    'L': '└',
    'J': '┘'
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

def available_pipes(board: dict, x: int, y: int, dir: str):
    out = []
    neighbours = {
        'n': board[(x, y-1)] if y > 0 else '#',
        'e': board[(x+1, y)] if x < board['x'] else '#',
        's': board[(x, y+1)] if y < board['y']  else '#',
        'w': board[(x-1, y)] if x > 0 else '#',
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

def process_file(file: str):
    x = 0
    y = 0
    board = {}

    for line in file:
        line = line.strip()
        x = 0
        for c in line:
            board[(x, y)] = c
            x += 1
        y += 1

    board['x'] = x-1
    board['y'] = y-1
    board['pathable'] = x * y - len([b for b in board if board[b] == '#'])

    return board

def print_board(board: dict, visited: list, hx: int=-1, hy: int=-1, filled: set=set()):
    print("x ", end='')
    for x in range(board['x']+1):
        print(f"{str(x)[-1]} ", end='')
    print()
    for y in range(board['y']+1):
        print(f"{str(y)[-1]} ", end='')
        for x in range(board['x']+1):
            ch = board[(x, y)]
            ch = PRETTY_CONVERSION[board[(x, y)]] if (x, y) in visited else ch
            if x == hx and y == hy:
                ch = 'O'
            if (x,y) in list(filled):
                ch = 'X'
            print(f"{ch} ", end='')
        print()
    print('=' * 25)
    
def next_choice(board: dict, visited: list, pos: tuple, dir: str):
    while True:

        if board[pos] not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[board[pos]]:
            break

        dir = DIRECTION_CHANGE[board[pos]][dir]
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        
        if pos in visited:
            break

        visited.append(pos)

        if board[pos] == '.':
            return (pos, dir)
    return None

def cost(board: dict):
    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    return cost

def part_one(board: dict):
    while True:
        old_board = dict(board)
        for y in range(board['y']+1):
            for x in range(board['x']+1):
                if board[x,y] != '.':
                    continue

                pipe_connections = []
                all_connections = []

                neighbours = {
                    'n': board[(x, y-1)] if y > 0 else '#',
                    'e': board[(x+1, y)] if x < board['x'] else '#',
                    's': board[(x, y+1)] if y < board['y']  else '#',
                    'w': board[(x-1, y)] if x > 0 else '#',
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
                            board[(x,y)] = d
                            break
                elif len(all_connections) == 2:
                    for d in DIRECTION_CHANGE:
                        if len(set(DIRECTION_CHANGE[d].values()) & set(all_connections)) == 2:
                            board[(x,y)] = d
                            break
        if old_board == board:
            break
    return board

# def neighbours_blocked(board: dict, x: int, y: int):
#     print(f"Checking {(x,y)}")
#     visited = set(board['v'])
#     for head_dir in DIRECTION_MOVEMENT.values():
#         c = 0
#         hx, hy = x + head_dir[0], y + head_dir[1]
#         print(f"- {(hx, hy)}")
#         if hx < 0 or hy < 0 or hx > board['x'] or hy > board['y'] or (hx, hy) in visited:
#             continue
#         for direction in DIRECTION_MOVEMENT:
#             d = DIRECTION_MOVEMENT[direction]
#             nx, ny = hx + d[0], hy + d[1]
#             p = board[(nx, ny)] if (nx, ny) in board else '#'
#             print((nx, ny), p, end='')
#             if p == '#' or (nx, ny) in visited:
#                 continue
#             if p == '.' or direction in DIRECTION_CHANGE[p]:
#                 c += 1
#                 print(' yes')
#             else:
#                 print(' no')
#         if c < 2:
#             print(f"Blocked {(hx,hy)}")
#             return True
#     print()
#     return False