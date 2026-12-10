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
    # print_board(board)
    board = part_one(board)
    # print_board(board)
    # old_board = dict(board)
    choices = []

    direction = 'n'
    position = (0,0)
    
    board['v'].append(position)
    dot_count = len([b for b in board if board[b] == '.'])

    for i in range(300):
        
        if dot_count == 0:
            print(i)
            break

        choice = next_choice(board, position, direction)
        
        if choice and check_blocked_path(board, choice[0]): 
            choice = None

        if choice:
            position = choice[0]
            direction = choice[1]
            possible_pipes = available_pipes(board, position[0], position[1], direction)
            choices.append({
                'p': possible_pipes if possible_pipes else [],
                'd': direction,
                'pos': position
            })
            
            if len(possible_pipes) > 0:
                board[(position)] = possible_pipes[0]
                dot_count -= 1
                possible_pipes.pop(0)
        else:
            while choices:
                c = choices[-1]
                pos = c['pos']
                if len(c['p']) > 0:
                    position = pos
                    direction = c['d']
                    board[position] = c['p'].pop(0)
                    board['v'] = board['v'][0:board['v'].index(pos)+1]
                    break
                else:
                    choices.pop()
                    board[pos] = '.'
                    dot_count += 1
                    board['v'] = board['v'][0:board['v'].index(pos)]
        # print_board(board, position[0], position[1])
            
    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    print_board(board)
    print(cost)
    
def check_blocked_path(board: dict, position: tuple):
    to_fill = []
    visited = set(board['v'])
    
    for diff in DIRECTION_MOVEMENT.values():
        nx, ny = position[0] + diff[0], position[1] + diff[1]
        if nx < 0 or nx > board['x'] or ny < 0 or ny > board['y'] or board[(nx, ny)] == '#' or (nx, ny) in visited:
            to_fill = [position]

    if not to_fill:
        return False

    filled = set()

    while to_fill:
        current_pos = to_fill.pop()
        filled.add(current_pos)

        for diff in DIRECTION_MOVEMENT.values():
            nx, ny = current_pos[0] + diff[0], current_pos[1] + diff[1]
            
            if  nx < 0 or nx > board['x'] or ny < 0 or ny > board['y'] or board[(nx, ny)] == '#' or (nx, ny) in visited:
                continue
            
            if (nx, ny) not in filled:
                to_fill.append((nx, ny))

    return (len(filled)-1 != board['s'] - board['o'] - len(visited))


if __name__ == "__main__":
    main()