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
    
    for _ in range(15):
        print(len(requests))
        for request in list(requests):
            request_split = request.split(' ')
            
            if "at" in request:
                locations[request_split[0]] = (int(request_split[3].split(',')[0]), int(request_split[3].split(',')[1]))
                requests.remove(request)

            elif "between" in request:
                a = request_split[3]
                b = request_split[5]
                x = request_split[0]
                
                if a in locations and b in locations:
                    locations[request_split[0]] = (int((locations[a][0] + locations[b][0]) / 2), int((locations[a][1] + locations[b][1]) / 2))
                    requests.remove(request)
                elif x in locations and (a in locations or b in locations):
                    known = locations[a if a in locations else b]
                    unknown = b if a in locations else a
                    middle = locations[x]
                    diff = ((known[0]-middle[0])*-1, (known[1]-middle[0])*-1)
                    locations[unknown] = (middle[0]+diff[0], middle[1]+diff[1])
                    requests.remove(request)
            elif "from" in request:
                a = request_split[0]
                b = request_split[4]
                if (a in locations) ^ (b in locations):
                    diff = (int(request_split[2].split(',')[0]), int(request_split[2].split(',')[1]))
                    source = a if a in locations else b
                    destination = b if a in locations else a
                    if a in locations:
                        diff = (diff[0] * -1, diff[1] * -1)
                    locations[destination] = (diff[0] + locations[source][0], diff[1] + locations[source][1])
                    requests.remove(request)

    # for r in requests:
    #     print(r)
        
    print(locations["VP"])

    # for req in requests:
        # req_split = req.split(' ')
        # if "between" in req:
        #     x = req_split[0]
        #     a = req_split[3]
        #     b = req_split[5]
            
        #     if sum([a in locations, b in locations, x in locations]) > 1:
        #         print(req)
        #         print(f"{x} = {x in locations}")
        #         print(f"{a} = {a in locations}")
        #         print(f"{b} = {b in locations}")
        #         print('=' * 10)

        # elif "from" in req:
        #     a = req_split[0]
        #     b = req_split[4]
        #     if sum([a in locations, b in locations]) == 0:
        #         print(req)
        #         print(f"{a} = {a in locations}")
        #         print(f"{b} = {b in locations}")
        #         print('=' * 10)
        
        # else:
        #     print(req)
            
    # plt.scatter(*zip(*locations.values()))
    # plt.show()
                
if __name__ == "__main__":
    main()