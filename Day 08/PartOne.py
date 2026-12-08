import time

FILENAME = "./input .txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    inputs = [line.strip() for line in file]
    seed = inputs[0].split(' ')[1]
    start = int(inputs[1].split(' ')[2])
    length = int(inputs[2].split(' ')[2])
    
    s = seed
    n = 0
    
    while len(s) < start + length:
        s += s[n:2*n+1][::-1]
        n += 1
        
    print(s[start-1:start+length-1])

if __name__ == "__main__":
    main()