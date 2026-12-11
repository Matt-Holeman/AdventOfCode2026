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
    dot_count = len([b for b in board if board[b] == '.'])
    flood_id = 0
    
    path.append(position)

    while True:
        # input("Enter...")

        if dot_count == 0:
            break
        
        i += 1
        flood_id += 1
        
        if i % 1000 == 0:
            print(i, len(path), dot_count)
        
        if blocked_path(board, path, position, flood, flood_id):
            choice = None
        else:
            choice = next_choice(board, path, position, direction)

        if choice:
            position, direction = choice
            possible_pipes = available_pipes(board, position[0], position[1], direction)
            choices.append((possible_pipes, position, direction, len(path)))
            
            if possible_pipes:
                board[(position)] = possible_pipes[0]
                dot_count -= 1
                possible_pipes.pop(0)
        else:
            while choices:
                pipes, position, direction, path_len = choices[-1]
                if pipes:
                    board[position] = pipes.pop(0)
                    del path[path_len:]
                    break
                else:
                    choices.pop()
                    board[position] = '.'
                    dot_count += 1
                    del path[path_len-1:]
        # print_board(board, path)
    # print_board(board, path)
    print(cost(board))
    print(i)
    
def dot_neighours(board: dict, path: list, position: tuple):
    x, y = position
    
    for direction in ORTHODIAGONAL_MOVEMENT:
        dx, dy = ORTHODIAGONAL_MOVEMENT[direction]
        nx, ny = x + dx, y + dy
        
        if nx < 0 or nx > board['x'] or ny < 0 or ny > board['y']:
            continue
        
        pipe = board[(nx, ny)]
        
        if pipe != '.' or (nx, ny) in path:
            continue
        
        if n_count(board, path, (nx, ny)) < 2:
            return False
    return True
    
    
def n_count(board: dict, path: list, position: tuple):
    x, y = position
    count = 0
    
    for direction in DIRECTION_MOVEMENT:
        dx, dy = DIRECTION_MOVEMENT[direction]
        nx, ny = x + dx, y + dy
        
        if nx < 0 or nx > board['x'] or ny < 0 or ny > board['y']:
            continue

        pipe = board[(nx, ny)]
        
        if pipe == '#':
            continue

        if pipe == '.' or direction in DIRECTION_CHANGE[pipe]:
            count += 1
    return count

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

    if not dot_neighours(board, path, position):
        return True

    if not to_fill:
        return False

    while to_fill:
        cx, cy = to_fill.pop()

        if count > 50:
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

    return board['pathable'] != count + len(path_set)


if __name__ == "__main__":
    main()