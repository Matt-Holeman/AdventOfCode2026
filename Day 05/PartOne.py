import time
import math
import itertools
from functools import partial

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    line = ''.join([line.strip() for line in file])
    buttons = {}
    found_nums = set([0])
    processed_nums = set()

    for operation in line.split(' '):
        command = operation.replace('[', '').replace(']', '')
        if command.isnumeric():
            buttons[operation] = partial(app, num=int(command))
        elif '*' in command:
            buttons[operation] = partial(mult, num=int(command.replace('*', '')))
        elif '/' in command:
            buttons[operation] = partial(div, num=int(command.replace('/', '')))
        elif '->' in command:
            buttons[operation] = partial(rep, num1=int(command.split('->')[0]), num2=int(command.split('->')[1]))
        elif command == 'oct':
            buttons[operation] = partial(octal)
        elif command == 'bksp':
            buttons[operation] = partial(bksp)

    for _ in range(3):
        for num in list(found_nums):
            if num in processed_nums:
                continue
            for op in buttons:
                found_nums.add(int(buttons[op](num)))
            processed_nums.add(num)

    print(sum(found_nums))


def app(total: int, num: int):
    return int(str(total) + str(num))

def mult(total: int, num: int):
    return total * num

def div(total: int, num: int):
    return math.floor(total / num)

def rep(total: int, num1: int, num2: int):
    return int(str(total).replace(str(num1), str(num2)))

def octal(total: int):
    return int(str(oct(total)).replace('0o', ''))

def bksp(total: int):
    return str(total)[:-1] if str(total)[:-1] != '' else 0

if __name__ == "__main__":
    main()