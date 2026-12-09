import time
from Utils import *

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = process_file(file)
    # print_board(board)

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
    
    print_board(board)

    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    print(cost)



if __name__ == "__main__":
    main()