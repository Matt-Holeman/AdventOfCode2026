import time

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    inputs = [line.strip() for line in file]
    start = int(inputs[1].split(' ')[2])-1 + 100000000000000
    length = int(inputs[2].split(' ')[2])
    seed = inputs[0].split(' ')[1]
    
    for key_index in range(length):
        index = start+key_index
        while index > len(seed)-1:
            l = len(seed)
            n = 1
            while l <= index:
                l += n
                n += 1
            n -= 1
            index = abs(n-1)-abs(l-n-index)+n-1
        print(seed[index], end='')
    print()

if __name__ == "__main__":
    main()