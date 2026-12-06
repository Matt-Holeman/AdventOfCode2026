import time
import math

FILENAME = "./input.txt"

# It's Sunday. All of the below is a mess.

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    links = consume_file(file)
    n = int(math.sqrt(len(links)))
    mid_num = 1533 if FILENAME == './input.txt' else 21
    mid_coord = (46, 40)
    matrix = {}
    matrix[(mid_coord[0], mid_coord[1])] = mid_num

    d1 = links[mid_num][0]
    d3 = find_opposite(links, mid_num, d1)
    d2 = list(set(links[mid_num]) - set([d1, d3]))[0]
    d4 = find_opposite(links, mid_num, d2)

    matrix[(mid_coord[0], mid_coord[1]+1)] = d3
    matrix[(mid_coord[0]-1, mid_coord[1])] = d4
    matrix[(mid_coord[0], mid_coord[1]-1)] = d1
    matrix[(mid_coord[0]+1, mid_coord[1])] = d2

    fill_axis(links,matrix, mid_coord, (0, 1))
    fill_axis(links,matrix, mid_coord, (0, -1))
    fill_axis(links,matrix, mid_coord, (1, 0))
    fill_axis(links,matrix, mid_coord, (-1, 0))

    while True:
        tmp = dict(matrix)
        for y in range(mid_coord[1]-int(n/2), mid_coord[1]+int(n/2)):
            for x in range(mid_coord[0]-int(n/2), mid_coord[0]+int(n/2)):
                v = {}
                v[(x,y)] = matrix[(x,y)] if (x,y) in matrix else 0
                v[(x+1,y)] = matrix[(x+1,y)] if (x+1,y) in matrix else 0
                v[(x,y+1)] = matrix[(x,y+1)] if (x,y+1) in matrix else 0
                v[(x+1,y+1)] = matrix[(x+1,y+1)] if (x+1,y+1) in matrix else 0
                if list(v.values()).count(0) == 1:
                    nums = []
                    for i in v.values():
                        if i == 0:
                            continue
                        for x in links[i]:
                            if x in nums and x not in v.values():
                                for j in v:
                                    if v[j] == 0:
                                        matrix[j] = x
                                        break
                                break
                            else:
                                nums.append(x)
        if tmp == matrix:
            break

    output_matrix(matrix, n, mid_coord)

    for m in matrix:
        if matrix[m] in [1,2,3, 2026]:
            print(f"{m} == {matrix[m]}")

def find_opposite(links: dict, centre: int, num: int):
    for i in links[centre]:
        if i == num:
            continue

        if not set(links[i]) & set(links[num]) - set([centre]):
            return(i)
    return -1

def fill_axis(links: dict, matrix: dict, start: tuple, diff: tuple):
    step = (start[0] + diff[0], start[1] + diff[1])
    opposite = find_opposite(links, matrix[step], matrix[start])
    if opposite >= 0:
        matrix[(step[0] + diff[0], step[1] + diff[1])] = opposite
        fill_axis(links, matrix, (step[0], step[1]), diff)
    else:
        return
        
def output_matrix(matrix: dict, n: int, mid_coord: tuple):
    for y in range(mid_coord[1]-int(n/2), mid_coord[1]+int(n/2)+1):
        for x in range(mid_coord[0]-int(n/2), mid_coord[0]+int(n/2)+1):
            print(f"{matrix[(x,y)]}\t", end='') if (x,y) in matrix else print("0\t", end='')
        print("\n")

    print('=' * 40)

def consume_file(file: str):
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