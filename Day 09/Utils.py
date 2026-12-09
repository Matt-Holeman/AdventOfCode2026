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
HIGHLIGHT = {
    '#': '#',
    '.': 'o',
    '│': '║',
    '─': '═',
    '┌': '╔',
    '┐': '╗',
    '└': '╚',
    '┘': '╝'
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

    return board

def print_board(board: dict, hx: int=-1, hy: int=-1, pretty: bool=True):
    print("x ", end='')
    for x in range(board['x']+1):
        print(f"{str(x)[-1]} ", end='')
    print()
    for y in range(board['y']+1):
        print(f"{str(y)[-1]} ", end='')
        for x in range(board['x']+1):
            ch = PRETTY_CONVERSION[board[(x, y)]] if pretty else board[(x, y)]
            ch = HIGHLIGHT[ch] if hx + hy > 0 and x == hx and y == hy else ch
            print(f"{ch} ", end='')
        print()
    print('=' * 25)