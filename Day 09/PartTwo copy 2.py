import time
from Utils import *
import os
import subprocess

FILENAME = "./example.txt"


def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    board = part_one(process_file(file))
    choices = {}
    debug = False
    slow = False

    direction = 'n'
    position = (0,0)
    
    board['v'].append(position)

    print_board(board)

    for i in range(200):
        input("Press enter...")
        print(f"--- {i} ---")

        if '.' not in board.values():
            break

        choice = next_choice(board, position, direction)
        
        if choice and check_blocked_path(board, choice[0]): 
            choice = None
            if slow:
                input("Press enter")

        if choice:
            position = choice[0]
            direction = choice[1]
            possible_pipes = available_pipes(board, position[0], position[1], direction)
            choices[position] = {
                'p': possible_pipes if possible_pipes else [],
                'd': direction,
                'b': dict(board),
                'v': list(board['v'])
            }
            
            if len(possible_pipes) > 0:
                board[(position)] = possible_pipes[0]
                possible_pipes.pop(0)
        else:
            for pos in list(choices.keys())[::-1]:
                c = choices[pos]
                if len(c['p']) > 0:
                    board = dict(c['b'])
                    board['v'] = list(c['v'])
                    position = pos
                    direction = c['d']
                    board[position] = c['p'][0]
                    c['p'].pop(0)
                    break
                else:
                    choices.pop(pos)

        print_board(board, position[0], position[1])
            
    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    print_board(board)
    print(cost)
    
def check_blocked_path(board: dict, position: tuple):
    filled = set()
    i = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            if board[(x,y)] != '.' or (x,y) in filled or (x,y) == position:
                continue
            out = is_blocked(board, (x, y), position)
            i += 1
            if out[0]:
                return True
            filled.update(out[1])
            print((x,y))
            print_board(board, position[0], position[1], filled)
    print(i)
    return False
        
def is_blocked(board: dict, pos: tuple, path_head: tuple):
    if board[(pos[0], pos[1])] != '.':
        return
    
    filled = set()
    to_fill = [pos]
    blocked = True
    
    while to_fill:
        current_pos = to_fill.pop()
        filled.add(current_pos)
        px = current_pos[0]
        py = current_pos[1]
        for diff in DIRECTION_MOVEMENT.values():
            nx = px + diff[0]
            ny = py + diff[1]
            
            if (nx, ny) == path_head:
                blocked = False
            
            if (nx, ny) in board['v'] or nx < 0 or nx > board['x'] or ny < 0 or ny > board['y']:
                continue
            
            if (nx, ny) not in filled:
                to_fill.append((nx, ny))
    # if blocked:
    #     print_board2(board, filled, path_head[0], path_head[1])
    return (blocked, filled)
    
    


if __name__ == "__main__":
    main()