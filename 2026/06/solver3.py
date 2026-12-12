import math
from operator import pos

def print_square(square):
    print("********************************")
    for row in square:
        print(row)
    
    print("********************************")

def print_square_3_by_3(square, position):
    print("--------")
    print(f"Position : {position}")
    x, y = position
    for i in range(x-1, x+2):
        row = []
        for j in range(y-1, y+2):
            if i>=0 and i<len(square) and j>=0 and j<len(square):
                row.append(square[i][j])
            else:
                row.append(-1)
        print(row)
    print("--------")

def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    lights = {}
    for line in content.splitlines():
        numbers = line.split("-")
        main_light = numbers[0]
        connected_light = numbers[1].split(",")
        if debug:
            print(f"main light : {main_light} - connected : {connected_light}")
        if lights.get(main_light):
            lights[main_light] = list(set(lights[main_light] + connected_light))
        else :
            lights[main_light] = connected_light
        for l in connected_light:
            if lights.get(l):
                lights[l] = list(set(lights[l] + [main_light]))
            else:
                lights[l] = [main_light]

    print(max([len(connected) for connected in lights.values()]))
    print(f"Lights : {lights}")
    square_size = int(math.sqrt(len(lights)))
    corners = [light for light, connected in lights.items() if len(connected) == 2]

    print(f"Square size : {square_size}")
    print(f"Corners : {corners}")
    
    
    square = [[-1 for _ in range(square_size)] for _ in range(square_size)]
    already_placed = {}
    to_place = set(lights.keys())
    x = corners.pop()
    square[0][0] = x
    neighbors = lights.get(x)
    y = neighbors[0]
    z = neighbors[1]
    square[0][0] = x
    already_placed[x] = (0,0)
    square[0][1] = y
    already_placed[y] = (0,1)
    square[1][0] = z
    already_placed[z] = (1,0)
    #neighbor_x = lights.get(y)
    #neighbor_y = lights.get(z)
    #u = list(set(neighbor_x).intersection(neighbor_y))
    for a in [x,y,z]:
        to_place.remove(a)
    if debug:
        print(f"To place : {to_place}")
        print(f"Already placed : {already_placed}")
    previous_size_to_place = len(to_place)+1
    #print_square(square)
    while len(to_place) > 0 and len(to_place) < previous_size_to_place:
        previous_size_to_place = len(to_place)
        if debug:
            print(f"To place : {to_place}")
            print(f"Already placed : {already_placed}")
            print(f"Lights : {lights}")
        previous_to_place = to_place.copy()
        for light in previous_to_place:
            connected = lights.get(light)

            l = list(set(connected).intersection(already_placed.keys()))
            #print(f"light {light} : {l}")
            if len(l)>=2:
                #print(f"Light {light} has 2 already placed neighbors : {l}")
                #print(f"To place : {to_place}")
                (x1, y1) = already_placed[l[0]]
                (x2, y2) = already_placed[l[1]]
                if square[x1][y2] == -1:
                    square[x1][y2] = light
                    already_placed[light] = (x1, y2)
                elif square[x2][y1] == -1:
                    square[x2][y1] = light
                    already_placed[light] = (x2, y1)
                else:
                    print(f"Error : light {light} cannot be placed with neighbors {l}")
                    return
                #print(f"truc {light}")
                #print_square(square)
                to_place.remove(light)
                
        
        previous_placed = already_placed.copy()
        for light in previous_placed.keys():
            light_pos = already_placed.get(light)
            connected = lights.get(light)
            l = list(set(connected).intersection(to_place))
            l_placed = list(set(connected).intersection(already_placed.keys()))
            #print(l_placed)
            if len(l) == 1:
                if debug:
                    print(f"Already placed : {already_placed}")
                    print_square(square)
                    print(f"Light {light} has 1 unplaced neighbor : {l}")
                    print(f"Light {light} has {len(l_placed)} already placed neighbors : {l_placed}")
                    print_square_3_by_3(square, light_pos)
                #print(f"Light avec un seul manquant : {light}")
                #print(f"Light position : {light_pos}")
                possible_position = set()
                for i in range(light_pos[0]-1, light_pos[0]+2):
                    for j in range(light_pos[1]-1, light_pos[1]+2):
                        if i>=0 and i<square_size and j>=0 and j<square_size:
                            if i==light_pos[0] or j==light_pos[1]:
                                possible_position.add((i,j))
                                #print(possible_position)
                possible_position.remove(light_pos)
                #print(f"Possible position : {possible_position}")
                #print(l_placed)
                #print(square)
                for u in l_placed:
                    if already_placed.get(u) in possible_position:
                        possible_position.remove(already_placed.get(u))
                    else: 
                        print(f"Error : {u} not in possible position {already_placed.get(u)} par rapport à {light}")
                        print(f"Possible position : {possible_position}")
                assert len(possible_position) == 1
                possible_position = list(possible_position)
                #print(f"Possible position : {possible_position}")
                already_placed[l[0]] = possible_position[0]
                square[possible_position[0][0]][possible_position[0][1]] = l[0]
                to_place.remove(l[0])
                       
    # print_square(square)
    print(f"Result : {square[square_size//2][square_size//2]}")
    print(already_placed)
    x1t, y1t = (47,30)
    x2t, y2t = (29,59)
    x3t, y3t = (56,35)
    x1,y1 = already_placed.get('1')
    x2,y2 = already_placed.get('2')
    x3,y3 = already_placed.get('3')
    x26, y26 = already_placed.get('2026')
    tx1 = x1t-x1
    tx2 = x2t-x2
    tx3 = x3t-x3

    ty1 = y1t-y1
    ty2 = y2t-y2
    ty3 = y3t-y3
    print(f"Translation : {tx1}, {tx2}, {tx3}")
    print(f"Translation : {ty1}, {ty2}, {ty3}")
    print(f"1 : {x1}, {y1} -> {x1+tx1}, {y1+ty1}")
    print(f"2 : {x2}, {y2} -> {x2+tx2}, {y2+ty2}")
    print(f"3 : {x3}, {y3} -> {x3+tx3}, {y3+ty3}")
    print(f"2026 : {x26}, {y26} -> {x26+tx1}, {y26+ty1}")


    print(f"1 : {already_placed['1']}")
    print(f"2 : {already_placed['2']}")
    print(f"3 : {already_placed['3']}")
    print(f"2026 : {already_placed['2026']}")
    #print_square(square)



#solve("input_example.txt", debug=True)
solve("input.txt", debug=False)