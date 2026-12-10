import time
from matplotlib import pyplot as plt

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
    
    for _ in range(20):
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

            elif "from" in request:
                if (request_split[4] in locations) ^ (request_split[0] in locations):
                    a = locations[request_split[4]] if request_split[4] in locations else locations[request_split[0]]
                    b_code = request_split[4] if request_split[4] not in locations else request_split[0]
                    diff = (int(request_split[2].split(',')[0]), int(request_split[2].split(',')[1]))
                    
                    if request_split[0] in locations:
                        diff = (diff[0] * -1, diff[1] * -1)
                        print(request)
                        print(f"Diff: {diff}")
                        print(f"A: {a}")
                        print(f"request_split[0]: {request_split[0]} => {locations[request_split[0]] if request_split[0] in locations else '_'}")
                        print(f"request_split[4]: {request_split[4]} => {locations[request_split[4]] if request_split[4] in locations else '_'}")
                        print(f"{b_code} = {diff[0]+a[0], diff[1]+a[1]}")
                        print('=' * 10)
                        break
                    locations[b_code] = (diff[0]+a[0], diff[1]+a[1])
        
    # plt.scatter(*zip(*locations.values()))
    # plt.show()

if __name__ == "__main__":
    main()