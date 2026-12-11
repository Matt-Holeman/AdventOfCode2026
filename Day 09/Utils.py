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

def next_choice(board: dict, path: list, pos: tuple, dir: str):
    while True:

        if board[pos] not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[board[pos]]:
            break

        dir = DIRECTION_CHANGE[board[pos]][dir]
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        
        if pos in path:
            return (pos, dir)

        path.append(pos)

        if board[pos] == '.':
            return (pos, dir)
    return None

def is_looped(board: dict, pos: tuple):
    dir = list(DIRECTION_CHANGE[board[pos]].values())[0]
    checked = []
    
    while True:

        if board[pos] not in DIRECTION_CHANGE or dir not in DIRECTION_CHANGE[board[pos]]:
            break

        dir = DIRECTION_CHANGE[board[pos]][dir]
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        
        if pos in checked and len(checked) < board['pathable']:
            return True

        checked.append(pos)

        if board[pos] == '.':
            return False
    return None

def available_pipes(board: dict, position: tuple, dir: str):
    x, y = position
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

def blocked_path(board: dict, path: list, position: tuple, flood: list, flood_id: int):
    to_fill = []
    x, y = position
    count = 0
    path_set = set(path)

    flood[x][y] = flood_id
    
    for dx, dy in DIRECTION_MOVEMENT.values():
        nx, ny = x + dx, y + dy
        if nx < 0 or nx > board['x'] or ny < 0 or ny > board['y'] or board[(nx, ny)] == '#' or (nx, ny) in path_set:
            to_fill = [position]
            break

    while to_fill:
        cx, cy = to_fill.pop()

        if count > 100:
            return False

        for dx, dy in DIRECTION_MOVEMENT.values():
            nx, ny = cx + dx, cy + dy
            
            if  nx < 0 or nx > board['x'] or ny < 0 or ny > board['y']:
                continue

            if flood[nx][ny] == flood_id or board[(nx, ny)] == '#' or (nx, ny) in path_set:
                continue
            
            flood[nx][ny] = flood_id
            count += 1
            to_fill.append((nx, ny))

    print_board(board, path, flood, flood_id)
    return board['pathable'] != count + len(path_set)

def propagate_mandatory_pipes(board: dict, position: tuple):
    x, y = position
    to_fill = []
    filled = []
    
    for dx, dy in DIRECTION_MOVEMENT.values():
        nx, ny = x + dx, y + dy
    
        if 0 <= nx <= board['x'] and 0 <= ny <= board['y']:
            to_fill.append((nx, ny))
    
    while to_fill:
        cx, cy = to_fill.pop()
        
        for dx, dy in DIRECTION_MOVEMENT.values():
            pipe_connections = []
            all_connections = []
            nx, ny = cx + dx, cy + dy
            
            if  nx < 0 or nx > board['x'] or ny < 0 or ny > board['y']:
                continue
            
            if board[(nx, ny)] != '.':
                continue
                
            neighbours = {
                'n': board[(nx, ny-1)] if ny > 0 else '#',
                'e': board[(nx+1, ny)] if nx < board['x'] else '#',
                's': board[(nx, ny+1)] if ny < board['y']  else '#',
                'w': board[(nx-1, ny)] if nx > 0 else '#',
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
                        board[(nx,ny)] = d
                        to_fill.append((nx, ny))
                        filled.append((nx, ny))
                        break
            elif len(all_connections) == 2:
                for d in DIRECTION_CHANGE:
                    if len(set(DIRECTION_CHANGE[d].values()) & set(all_connections)) == 2:
                        board[(nx,ny)] = d
                        to_fill.append((nx, ny))
                        filled.append((nx, ny))
                        break
                
    return filled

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

def print_board(board: dict, path: list=[], flood: list=[], flood_id: int=-1):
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
            print(f"{ch} ", end='')
        print()
    print('=' * 22)

def cost(board: dict):
    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    return cost