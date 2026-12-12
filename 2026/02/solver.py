

waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
waypoints_2 = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def solve(file_name, debug=False, instructions=None):
    if instructions is None:
        with open(file_name, 'r') as f:
            content = f.read()
        content = content.replace("\n", "")
        instructions = [c for c in content]
    
    traveled_distance = 0
    previous_waypoint = 0
    for instruction in instructions:
        current_waypoint = waypoints[instruction]
        traveled_distance += (current_waypoint - previous_waypoint)
        if current_waypoint <= previous_waypoint :
            traveled_distance += 6
        previous_waypoint = current_waypoint
        if debug:
            print(f"Instruction: {instruction}, Current Waypoint: {current_waypoint}, Previous Waypoint: {previous_waypoint}, Traveled Distance: {traveled_distance}")

    
    print(f'Result: {traveled_distance}')

def solve2(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    content = content.replace("\n", "")
    colors = [c for c in content]
    colors = sorted(colors, key=waypoints_2.get, reverse=True)
    if debug:
        print(f"Content: {content}")
        print(f"Colors: {colors}")
    solve(colors, instructions=colors, debug=debug)
    


print(f"*** Part 1 ***")
print("*** Example ***")
solve("input_example.txt", debug=True)
print("*** Real ***")
solve("input.txt")

print(f"*** Part 2 ***")
print("*** Example ***")
solve2("input_example_2.txt", debug=True)
print("*** Real ***")
solve2("input.txt")

