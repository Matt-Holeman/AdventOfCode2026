import time

FILENAME = "./input.txt"

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file)
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    locations = {}
    requests = [line.strip() for line in file]
    
    while "SHOVEL" not in locations:
        for request in requests:
            request_split = request.split(' ')
            if request_split[0] in locations:
                continue
            
            if "at" in request:
                loc = request_split[3]
                locations[request_split[0]] = (int(loc.split(',')[0]), int(loc.split(',')[1]))
            elif "between" in request:
                a = request_split[3]
                b = request_split[5]

                if a not in locations or b not in locations:
                    continue
                
                locations[request_split[0]] = (int((locations[a][0] + locations[b][0]) / 2), int((locations[a][1] + locations[b][1]) / 2))

            elif "from" in request:
                if request_split[4] not in locations:
                    continue
                a = locations[request_split[4]]
                diff = request_split[2]
                locations[request_split[0]] = (int(diff.split(',')[0]) + a[0], int(diff.split(',')[1]) + a[1])

    print(locations["SHOVEL"])
        

if __name__ == "__main__":
    main()