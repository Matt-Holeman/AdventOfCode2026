import time
import os
import subprocess

FILENAME = "./input.txt"
DIRECTIONS = ['n', 'e', 's', 'w']
CONNECTIONS = {
    'n': ['F', '7', '|'],
    'e': ['J', '7', '-'],
    's': ['J', 'L', '|'],
    'w': ['F', 'L', '-']
}
PIPES = {
    'es': 'F',
    'nw': 'J',
    'sw': '7',
    'en': 'L',
    'ew': '-',
    'ns': '|'
}
COSTS = {
    '#': 0,
    '.': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def main():
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = {}
    y = 0
    x = 0
    max_x = -1
    max_y = -1
    
    for line in [l.strip() for l in file]:
        x = 0
        for point in line:
            board[(x, y)] = point
            x += 1
        y += 1
    
    max_x = x-1
    max_y = y-1
    
    output_board(board, max_x, max_y)

    while True:
        old_board = dict(board)
        for y in range(max_y+1):
            for x in range(max_x+1):
                resolve_pipe(board, max_x, max_y, x, y)
        if old_board == board:
            break
    
    output_board(board, max_x, max_y) 
    output_board(board, max_x, max_y, nice=False)

    cost = 0
    for y in range(max_y+1):
        for x in range(max_x+1):
            cost += COSTS[board[(x, y)]] * (1 + (x * 1000) + (y))
    print(cost)
    
def resolve_pipe(board: dict, max_x: int, max_y: int, x: int, y: int):
    connected_pipes = []
    all_connections = []
    
    if board[(x, y)] != '.':
        return

    neighouring_nodes = {
        'n': (board[(x, y-1)] if y > 0 else '#'),
        's': (board[(x, y+1)] if y < max_y else '#'),
        'w': (board[(x-1, y)] if x > 0 else '#'),
        'e': (board[(x+1, y)] if x < max_y else '#')
    }
    
    for d in DIRECTIONS:
        if neighouring_nodes[d] in CONNECTIONS[d]:
            connected_pipes.append(d)
            all_connections.append(d)
        
        if neighouring_nodes[d] == '.':
            all_connections.append(d)

    connected_pipes.sort()
    all_connections.sort()
    
    if len(connected_pipes) == 2:
        board[(x, y)] = PIPES[''.join(connected_pipes)]
    elif len(all_connections) == 2:
        board[(x, y)] = PIPES[''.join(all_connections)]
    
def output_board(board: dict, max_x: int, max_y: int, hx: int=-1, hy: int=-1, nice: bool=True):
    print("+\t", end='')
    for x in range(max_x+1):
        print(f"{str(x)[-1:]} ", end='')
    print()
    for y in range(max_y+1):
        print(f"{y}\t", end='')
        for x in range(max_x+1):
            c = f"{replace_characters(board[(x,y)])} " if nice else f"{board[(x,y)]} "
            print("x " if x == hx and y == hy else c, end='')
        print()
    print('=' * 15)
        
def replace_characters(string: str):
    return string.replace('F', '┌').replace('J', '┘').replace('7', '┐').replace('L', '└').replace('-', '─').replace('|', '│')

if __name__ == "__main__":
    main()