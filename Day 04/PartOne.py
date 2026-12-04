import time

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    c = 0
    
    for line in file:
        line = line.strip()
        
        for chunk_size in range(1, len(line)+1):
            found = True
            split_string = [line[i:i+chunk_size] for i in range(0, len(line), chunk_size)]
            for i in range(0, chunk_size):
                char_list = list(filter(None, [s[i:i+1] for s in split_string]))
                if len(set(char_list)) >= 3 or (len(set(char_list)) == 2 and '?' not in char_list):
                    found = False
                    break
            
            if found:
                c += chunk_size
                break
    print(c)
                
            
if __name__ == "__main__":
    main()