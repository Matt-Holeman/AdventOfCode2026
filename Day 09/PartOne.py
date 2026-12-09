import time
from Utils import *

FILENAME = "./example.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = process_file(file)
    print_board(board)

    for y in range(board['y']+1):
        for x in range(board['x']+1):
            pipe_connections = []
            all_connection = []

            neighbours = {
                'n': board[(x, y-1)] if y > 0 else '#',
                'e': board[(x+1, y)] if x < board['x'] else '#',
                's': board[(x, y+1)] if y < board['y']  else '#',
                'w': board[(x-1, y)] if x > 0 else '#',
            }

            for d in DIRECTIONS:
                if neighbours[d] == '.':
                    all_connection.append(d)
                    continue

                if neighbours[d] in DIRECTION_CHANGE[board[(x,y)]]:
                    pipe_connections.append(d)
                    all_connection.append(d)



if __name__ == "__main__":
    main()