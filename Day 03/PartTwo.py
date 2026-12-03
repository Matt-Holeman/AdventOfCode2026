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
    trees = []
    c = 0
    for l in file:
        matrix.append(list(l.strip()))

    matrix = [list(reversed(col)) for col in zip(*matrix)]
    
    for y in range(len(matrix)):
        for x in range(len(matrix[y])):
            if matrix[x][y] == '#':
                trees.append((x,y))
    
    for tree_1 in trees:
        for tree_2 in trees:
            if tree_1 == tree_2:
                continue
            
            if tree_2[0] >= tree_1[0] and tree_2[1] > tree_1[1]:
                diff = (tree_2[0]-tree_1[0], tree_2[1]-tree_1[1])
                tree_3 = (tree_2[0]+diff[1], tree_2[1]-diff[0])
                tree_4 = (tree_3[0]-diff[0], tree_3[1]-diff[1])
                
                if tree_3[0] < 0 or tree_4[0] < 0 or tree_3[1] < 0 or tree_4[1] < 0:
                    continue
                
                if tree_3[0] >= len(matrix[0]) or tree_4[0] >= len(matrix[0]) or tree_3[1]  >= len(matrix) or tree_4[1] >= len(matrix):
                    continue
                
                if '#' == matrix[tree_1[0]][tree_1[1]] == matrix[tree_2[0]][tree_2[1]] == matrix[tree_3[0]][tree_3[1]] == matrix[tree_4[0]][tree_4[1]]:
                    c += 1
    print(c)

if __name__ == "__main__":
    main()