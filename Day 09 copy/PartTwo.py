import time
import os
import subprocess

FILENAME = "./example.txt"
DIRECTIONS = ['n', 'e', 's', 'w']
OPPOSITE_DIRECTION = {
    'n': 's',
    's': 'n',
    'e': 'w',
    'w': 'e'
}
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

REVERSED_PIPES = {
    v: k for k, v in PIPES.items()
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

PATHING = {
    'n': (0, -1),
    'e': (1, 0),
    's': (0, 1),
    'w': (-1, 0)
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

    resolve_forced_pipes(board, max_x, max_y)
    # board[(0, 2)] = 'L'
    # board[(1, 2)] = 'J'
    output_board(board, max_x, max_y)
    step_through(board, 0, 0, max_x, max_y)
    output_board(board, max_x, max_y)
    print(in_loop(board, 0, 0))
    
def step_through(board, x: int, y: int, max_x: int, max_y: int):
    current_position = (x, y)
    previous_direction = REVERSED_PIPES[board[current_position]][0]
    choices = []
    
    for i in range(3):
        if board[current_position] == '.':
           choices.append({current_position: CONNECTIONS[OPPOSITE_DIRECTION[previous_direction]]})
           print(choices)
           print(choices[-1])
           board[current_position] = choices[-1][current_position][0]

        next_direction = REVERSED_PIPES[board[current_position]].replace(previous_direction, '')
        previous_direction = OPPOSITE_DIRECTION[next_direction]
        direction_diff = PATHING[next_direction]
        current_position = (current_position[0] + direction_diff[0], current_position[1] + direction_diff[1])
        
        if current_position[0] < 0 or current_position[0] > max_x or current_position[1] < 0  or current_position[1] > max_y:
            choices[-1][current_position]
        print(current_position)
        print('=' * 15)
      
    
def in_loop(board: dict, x: int, y: int):
    current_position = (x,y)
    path = [current_position]
    previous_direction = REVERSED_PIPES[board[current_position]][0]
    
    while True:
        next_direction = REVERSED_PIPES[board[current_position]].replace(previous_direction, '')
        previous_direction = OPPOSITE_DIRECTION[next_direction]
        direction_diff = PATHING[next_direction]
        current_position = (current_position[0] + direction_diff[0], current_position[1] + direction_diff[1])
        if current_position in path:
            return True
        elif board[current_position] == '.':
            return False
        else:
            path.append(current_position)
    
def resolve_forced_pipes(board: dict, max_x: int, max_y):
    while True:
        old_board = dict(board)
        for y in range(max_y+1):
            for x in range(max_x+1):
                connected_pipes = []
                all_connections = []
                
                if board[(x, y)] != '.':
                    continue
                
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
        if old_board == board:
            break
    
def output_board(board: dict, max_x: int, max_y: int, hx: int=-1, hy: int=-1, nice: bool=True):
    print("+ ", end='')
    for x in range(max_x+1):
        print(f"{x} ", end='')
    print()
    for y in range(max_y+1):
        print(f"{y} ", end='')
        for x in range(max_x+1):
            c = f"{replace_characters(board[(x,y)])} " if nice else f"{board[(x,y)]} "
            print("x " if x == hx and y == hy else c, end='')
        print()
    print('=' * 15)
        
def replace_characters(string: str):
    return string.replace('F', '┌').replace('J', '┘').replace('7', '┐').replace('L', '└').replace('-', '─').replace('|', '│')

if __name__ == "__main__":
    main()