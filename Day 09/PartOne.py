import time

FILENAME = "./input.txt"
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

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = process_file(file)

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

    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    print(cost)
    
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

if __name__ == "__main__":
    main()