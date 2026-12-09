import time
from Utils import *
import os
import subprocess

FILENAME = "./input.txt"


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

    direction = 'n'
    position = (0,0)

    print_board(board)

    cost = 0
    for y in range(board['y']+1):
        for x in range(board['x']+1):
            cost += COSTS[board[(x, y)]] * (1 + y + x * 1000)
    print(cost)

    for _ in range(100):
        input("Press enter...")

        if '.' not in board.values():
            break

        choice = next_choice(board, position, direction)
        backtrack = True

        if choice:
            position = choice[0]
            direction = choice[1]
            possible_pipes = available_pipes(board, position[0], position[1], direction)
            choices[position] = {
                'p': possible_pipes if possible_pipes else [],
                'd': direction
            }
            if len(possible_pipes) > 0:
                board[(position)] = possible_pipes[0]
                possible_pipes.pop(0)
                backtrack = False

        if backtrack:
            for _ in range(board['x'] * board['y']):
                if position in choices and len(choices[position]['p']) > 0:
                    board[position] = choices[position]['p'][0]
                    choices[position]['p'].pop(0)
                    direction = choices[position]['d']
                    break
                else:
                    choices.pop(position)
                    choice = prev_choice(board, position, DIRECTIONS[direction], choices)
                    board[position] = old_board[position]
                    position = choice[0]
                    direction = DIRECTIONS[choice[1]]

        [print(f"{c} ==> {choices[c]}") for c in choices]
        print(position, direction)
        print_board(board, position[0], position[1])


def next_choice(board: dict, pos: tuple, dir: str):
    for _ in range(board['x'] * board['y']):

        if dir not in DIRECTION_CHANGE[board[pos]]:
            break

        dir = DIRECTION_CHANGE[board[pos]][dir]
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        if board[pos] == '.':
            return (pos, dir)
    return None

def prev_choice(board: dict, pos: tuple, dir: str, choices: dict={}):
    for _ in range(board['x'] * board['y']):
        if pos in choices:
            return (pos, dir)
        pos = (pos[0] + DIRECTION_MOVEMENT[dir][0], pos[1] + DIRECTION_MOVEMENT[dir][1])
        dir = DIRECTION_CHANGE[board[pos]][dir] if board[pos] != '.' else dir
    return None


if __name__ == "__main__":
    main()