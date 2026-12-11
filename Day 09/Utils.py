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

def print_board(board: dict, path: list=[], hx: int=-1, hy: int=-1, flood: list=[], flood_id: int=-1):
    print("x ", end='')
    for x in range(board['x']+1):
        print(f"{str(x)[-1]} ", end='')
    print()
    for y in range(board['y']+1):
        print(f"{str(y)[-1]} ", end='')
        for x in range(board['x']+1):
            ch = board[(x, y)]
            ch = PRETTY_CONVERSION[board[(x, y)]] if (x, y) in path else ch
            if flood and flood[x][y] == flood_id:
                ch = 'X'
            if x == hx and y == hy:
                ch = 'O'
            print(f"{ch} ", end='')
        print()
    print('=' * 22)
    
def next_choice(board: dict, path: list, pos: tuple, dir: str):
    while True:

        if board[pos] not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[board[pos]]:
            break

        dir = DIRECTION_CHANGE[board[pos]][dir]
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        
        if pos in path:
            break

        path.append(pos)

        if board[pos] == '.':
            return (pos, dir)
    return None

def cost(board: dict):
    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    return cost