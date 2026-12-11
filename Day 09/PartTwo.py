import time
from Utils import *
from PartOne import solve as part_one

FILENAME = "./input.txt"


def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = part_one(file)

    choices = []
    path = []
    i = 0
    direction = 'n'
    position = (0,0)
    flood = [[0] * (board['y'] + 2) for _ in range(board['x'] + 2)]
    flood_id = 0
    
    print_board(board, path)
    
    path.append(position)

    while True:
        # input("Enter...")
        # print(f"----- {i} -----")
        if len(path) - board['pathable'] == 0:
            break
        
        if i % 1000 == 0:
            print(len(path))
        
        i += 1
        flood_id += 1
        
        if not blocked_path(board, path, position, flood, flood_id):
            choice = next_choice(board, path, position, direction)
            if choice:
                position, direction = choice
                possible_pipes = available_pipes(board, position, direction)
                
                if possible_pipes:
                    board[(position)] = possible_pipes.pop(0)
                    propagated_pipes = propagate_mandatory_pipes(board, position)
                    choices.append((possible_pipes, position, direction, propagated_pipes, len(path)))
                    
                    looped = False
                    
                    for c in propagated_pipes:
                        if is_looped(board, c):
                            looped = True
                            break
                    if not looped:
                        continue

        while choices:
            pipes, position, direction, dots_changed, path_len = choices[-1]
            for dot in dots_changed:
                board[dot] = '.'
            if pipes:
                board[position] = pipes.pop(0)
                del path[path_len:]
                break
            else:
                choices.pop()
                board[position] = '.'
                del path[path_len-1:]
        # print(choices)
        # print_board(board, path)
    print_board(board, path)
    print(cost(board))
    print(i)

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

    # print_board(board, path, flood, flood_id)
    return board['pathable'] != count + len(path_set)


if __name__ == "__main__":
    main()