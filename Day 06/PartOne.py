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
    links = {}
    corner = 0
    for line in file:
        split_str = line.strip().split('-')
        a = split_str[0]
        for b in split_str[1].split(','):
            if b in links:
                links[b].append(a)
            else:
                links[b] = [a]

            if a in links:
                links[a].append(b)
            else:
                links[a] = [b]

    for _ in range(math.ceil(math.sqrt(len(links))/2)):
        if corner == 0:
            for l in links:
                if(len(links[l])) == 2:
                   corner = l
                   break
        else:
            for d in links[links[corner][0]]:
                if d != corner and d in links[links[corner][1]]:
                    for l in list(links[corner]):
                        remove_link(links, l)
                    corner = d
                    break

    print(corner)


def remove_link(links: dict, num: int):
    links.pop(num)
    for l in links:
        if num in links[l]:
            links[l].remove(num)
            

if __name__ == "__main__":
    main()