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
    old_board = dict(board)
    choices = {}
    debug = True
    slow = False

    direction = 'n'
    position = (0,0)
    
    board['v'].append(position)

    print_board(board)

    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)

    for i in range(61):
        if i % 1000 == 0 or debug:
            print(f"--- {i} ---")

        if '.' not in board.values():
            break

        choice = next_choice(board, position, direction)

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

        if i % 1000 == 0 or debug:
            print(position, direction)
            print_board(board, position[0], position[1])
            if slow:
                input("Press enter")
                
    check_blocked_path(board, position)
    
def check_blocked_path(board: dict, position: tuple):
    path_position = position
    print('-' * 30)
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            if board[(x,y)] != '.':
                continue
            
            checker_positior = (x,y)
            visited = [checker_positior]
            direction = ''
            print_board(board, x, y)
            
            for i in range(10):
                cx = checker_positior[0]
                cy = checker_positior[1]
                print(checker_positior, direction)
                
                neighbours = {
                    'n': {
                        'pos': (cx, cy-1),
                        'blocked': (cx, cy-1) in board['v'] or (cx, cy-1) in visited
                    },
                    'e': {
                        'pos': (x+1, y),
                        'blocked': (cx+1, cy) in board['v'] or (cx+1, cy) in visited
                    },
                    's': {
                        'pos': (cx, cy+1),
                        'blocked': (cx, cy+1) in board['v'] or (cx, cy+1) in visited
                    },
                    'w': {
                        'pos': (cx-1, cy),
                        'blocked': (cx-1, cy) in board['v'] or (cx-1, cy) in visited
                    },
                }

                for neighbour in neighbours:
                    n = neighbours[neighbour]
                    if not 0 <= n['pos'][0] < board['x'] or not 0 <= n['pos'][1] < board['y']:
                        n['blocked'] = True
                        
                [print(f"{n} => {neighbours[n]}") for n in neighbours]
                
                if neighbours['n']['blocked'] and neighbours['e']['blocked'] and neighbours['s']['blocked'] and neighbours['w']['blocked']:
                    return True
                
                if not neighbours['n']['blocked'] and not neighbours['e']['blocked'] and not neighbours['s']['blocked'] and not neighbours['w']['blocked']:
                    if not direction:
                        continue
                    elif direction == 'n':
                        direction = 'e'
                    elif direction == 'e':
                        direction = 's'
                    elif direction == 's':
                        direction = 'w'
                    elif direction == 'w':
                        direction = 'n'
                
                if neighbours['n']['blocked'] and not neighbours['w']['blocked']:
                    direction = 'w'
                elif neighbours['w']['blocked'] and not neighbours['s']['blocked']:
                    direction = 's'
                elif neighbours['s']['blocked'] and not neighbours['e']['blocked']:
                    direction = 'e'
                elif neighbours['e']['blocked'] and not neighbours['n']['blocked']:
                    direction = 'n'
                
                checker_positior = (checker_positior[0] + DIRECTION_MOVEMENT[direction][0], checker_positior[1] + DIRECTION_MOVEMENT[direction][1])
                print(checker_positior, direction)
                print_board(board, checker_positior[0], checker_positior[1])
            return
    


if __name__ == "__main__":
    main()