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
    choices = []
    visited = []
    path = []
    i = 0
    flood_id = 0
    
    board, pathable = process_file(file)
    print_board(board, path)
    board = part_one(board)
    
    flood = [[0] * len(board[0]) for _ in range(len(board))]
    visited = [[0] * len(board[0]) for _ in range(len(board))]
    
    direction = 'n'
    position = (1,1)
    visited[1][1] = 1
    
    start = time.time()
    
    # print("Starting Board:")
    # print_board(board, path)
    
    path.append(position)

    while True:
        
        if i % 1000 == 0:
            end = time.time()
            print(i, len(path), pathable, f"{round((end-start) * 10**3)}ms")
            start = time.time()

        if len(path) - pathable == 0:
            break
        
        i += 1
        flood_id += 1
        
        if not blocked_path(board, len(path), visited, position, pathable, flood, flood_id):
            choice = next_dot(board, path, visited, position, direction)
            if choice:
                position, direction = choice
                x, y = position
                possible_pipes = available_pipes(board, position, direction)
                
                if possible_pipes:
                    board[y][x] = possible_pipes.pop(0)
                    propagated_pipes = propagate_mandatory_pipes(board, position)
                    choices.append((possible_pipes, position, direction, propagated_pipes, len(path)))
                    # print(f"Choice Made: {position, direction}")
                    # print(f"Pipes Propagated: {propagated_pipes}")
                    # print_board(board, path)
                    
                    looped = False
                    
                    for c in propagated_pipes:
                        if is_looped(board, c, pathable):
                            looped = True
                            break
                    if not looped:
                        continue

        while choices:
            # print(f"Backtracking...")
            pipes, position, direction, dots_changed, path_len = choices[-1]
            px, py = position
            for dx, dy in dots_changed:
                board[dy][dx] = '.'
            # print(f"Dots Reverted: {dots_changed}")
            # print_board(board, path)
            if pipes:
                board[py][px] = pipes.pop(0)
                # print(f"New Pipe.")
                # print_board(board, path)
                choices.pop()
                choices.append((pipes, position, direction, propagate_mandatory_pipes(board, position), len(path)))
                for vx, vy in path[path_len:]:
                    visited[vy][vx] = 0
                del path[path_len:]
                break
            else:
                choices.pop()
                board[py][px] = '.'
                # print(f"New Dot.")
                # print_board(board, path)
                for vx, vy in path[path_len-1:]:
                    visited[vy][vx] = 0
                del path[path_len-1:]
    print_board(board, path)
    print(cost(board))
    print(i)

def blocked_path(board: list, path_len: int, visited: list, position: tuple, pathable: int, flood: list, flood_id: int):
    to_fill = []
    x, y = position
    count = 0

    flood[y][x] = flood_id

    for dx, dy in DIRECTION_MOVEMENT.values():
        nx, ny = x + dx, y + dy
        if board[ny][nx] == '#' or visited[ny][nx]:
            to_fill = [position]
            break

    while to_fill:
        cx, cy = to_fill.pop()

        if count > 100:
            return False

        for dx, dy in DIRECTION_MOVEMENT.values():
            nx, ny = cx + dx, cy + dy

            if flood[ny][nx] == flood_id or board[ny][nx] == '#' or visited[ny][nx]:
                continue

            flood[ny][nx] = flood_id
            count += 1
            to_fill.append((nx, ny))

    return pathable != count + path_len


if __name__ == "__main__":
    main()