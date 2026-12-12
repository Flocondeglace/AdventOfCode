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
        lights[main_light]
    print(f"Lights : {lights}")
    while len(lights)>1:
        #print(len(lights))
        min_neighbors = min([len(connected) for connected in lights.values()])
        if min_neighbors < 4:
            print("here")
            max_neighbors = max([len(connected) for connected in lights.values()])
            print(max_neighbors)
            for light, connected in lights.items():
                if len(connected) == max_neighbors:
                    print(f"Result : " + light)
            break
        new_lights = dict(lights)
        for light, connected in lights.items():
            #print(f"light {light} connected {connected}")
            if len(connected) == min_neighbors:
                new_lights.pop(light)
                for c in connected:
                    new_lights[c].remove(light)
        lights = new_lights
        print(f"Lights : {lights}")

solve("input_example.txt", debug=True)
solve("input.txt", debug=False)