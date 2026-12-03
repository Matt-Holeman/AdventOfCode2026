import time

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    matrix = []
    c = 0
    for l in file:
        matrix.append(list(l.strip()))
    
    for y in range(len(matrix)):
        for x in range(len(matrix[y])):
            if matrix[y][x] == '#':
                for i in range(1, 1+min(len(matrix)-y-1, len(matrix[y])-x-1)):
                    if matrix[y][x] == matrix[y][x+i] == matrix[y+i][x] == matrix[y+i][x+i]:
                        c += 1

if __name__ == "__main__":
    main()