import time

FILENAME = "./input.txt"
WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']

def main():
    start = time.time()
    with open(FILENAME, "r", encoding="utf-8") as file:
        solve(file.read())
    end = time.time()
    print(f"Took: {round((end-start) * 10**3)}ms")

def solve(file : str):
    current_position = 'r'
    steps_taken = 0
    distance = 0
    
    for next_waypoint in file:
        distance = WAYPOINTS.index(next_waypoint) - WAYPOINTS.index(current_position)
        
        if distance <= 0:
            steps_taken += len(WAYPOINTS)
        steps_taken += distance
        current_position = next_waypoint
        
    print(steps_taken)


if __name__ == "__main__":
    main()