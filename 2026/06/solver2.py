import math
from operator import pos

def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    lights = {}
    for line in content.splitlines():
        numbers = line.split("-")
        main_light = numbers[0]
        connected_light = numbers[1].split(",")
        print(f"main light : {main_light} - connected : {connected_light}")
        if lights.get(main_light):
            lights[main_light] += connected_light
        else :
            lights[main_light] = connected_light
        for l in connected_light:
            if lights.get(l):
                lights[l] += main_light
            else:
                lights[l] = [main_light]

    print(f"Lights : {lights}")
    square_size = int(math.sqrt(len(lights)))
    corners = [light for light, connected in lights.items() if len(connected) == 2]

    print(f"Square size : {square_size}")
    print(f"Corners : {corners}")

    square = [[-1 for _ in range(square_size)] for _ in range(square_size)]
    
    to_place = [(corners.pop(), 0, 0)]
    u, x, y = to_place[0]
    neighbors = lights.get(u)
    square[0][0] = u
    square[0][1] = neighbors[0]
    square[1][0] = neighbors[1]
    neighbor_x = lights.get(neighbors[0])
    neighbor_y = lights.get(neighbors[1])
    u = list(set(neighbor_x).intersection(neighbor_y))
    for number_to_place in to_place:
        u, x, y = number_to_place
        print(u, x, y)
        neighbors = lights.get(u)
        for n in neighbors:
            lights[n].remove(u)
        square[x][y+1] = neighbors[0]
        square[x+1][y] = neighbors[1]
        neighbor_x = lights.get(neighbors[0])
        neighbor_y = lights.get(neighbors[1])
        u = list(set(neighbor_x).intersection(neighbor_y))
        print(neighbor_x)
        print(neighbor_y)
        print(u)
        assert len(u)==1
        u = u[0]
        square[x+1][y+1] = u
        print(f"Square : {square}")


solve("input_example.txt", debug=True)
#solve("input.txt", debug=False)