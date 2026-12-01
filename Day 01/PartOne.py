import time

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    d = dict()
    for line in file:
        n = line.strip()
        d[n] = d.get(n, 0) + 1

    print(get_largest(d, 3))

def get_largest(d : dict, c : int):
    l = -1
    for n in d:
        if l == -1 or d[n] > d[l]:
            l = n
    d.pop(l)
    if c == 1:
        return int(l)
    else:
        return int(l) * get_largest(d, c-1)


if __name__ == "__main__":
    main()