import time

FILENAME = "./example.txt"
MOVE = {'n': (0, -1), 'e': (1, 0), 's': (0, 1), 'w': (-1, 0)}

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    lake = [list(line.strip()) for line in file]
    queue = [(1, 1)]
    paths = [[(1, 1)]]
    successful = []
    completed = []

    while queue:
        cx, cy = queue.pop()

        if lake[cy][cx] == '#':
            continue

        for _, (dx, dy) in MOVE.items():
            nx, ny = (cx + dx, cy + dy)

            if lake[ny][nx] != '#' and (nx, ny) not in completed:
                queue.append((nx, ny))
                for p in paths:
                    if p[-1] == (cx, cy):
                        paths.append(p + [(nx, ny)])
                        
        
        completed.append((cx, cy))

    print_lake(lake)

def print_lake(lake: list, highlight: list=[]):
    print("x  ", end='')
    for x in range(len(lake[0])):
        if x % 10 == 0:
            print(f"{x:{' '}<3}", end='')
        else:
            print(f"{str(x)[-1]:{' '}<3}", end='')
    print()
    for y in range(len(lake)):
        if y % 10 == 0:
            print(f"{y:{' '}<3}", end='')
        else:
            print(f"{str(y)[-1]:{' '}<3}", end='')
        for x in range(len(lake[0])):
            ch = lake[y][x] if (x, y) not in highlight else 'o'
            print(f"{ch}  ", end='')
        print()
    print('-' * len(lake[0]) * 2)


if __name__ == "__main__":
    main()