import time
import math

FILENAME = "./example.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    links = process_file(file)
    corner = 0

    for l in links:
        if(len(links[l])) == 2:
            corner = l
            break

    for _ in range(math.ceil(math.sqrt(len(links))/2)-1):
        next = (set(links[links[corner][0]]) & set(links[links[corner][1]])) - set([corner])
        remove_location(links, list(links[corner]))
        corner = list(next)[0]

    print(corner)

def remove_location(links: dict, removals: list):
    for location in removals:
        links.pop(location)
        for link in links:
            if location in links[link]:
                links[link].remove(location)
                
def process_file(file: str):
    links = {}
    for line in file:
        split_str = line.strip().split('-')
        a = split_str[0]
        for b in split_str[1].split(','):
            a = int(a)
            b = int(b)
            if b in links:
                links[b].append(a)
            else:
                links[b] = [a]

            if a in links:
                links[a].append(b)
            else:
                links[a] = [b]
    return links
            
if __name__ == "__main__":
    main()