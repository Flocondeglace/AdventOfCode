
import re


def solve_instructions(words, start, debug=False):
    to_solve = set()
    to_solve.add(start)
    first = True
    while len(to_solve)>0 or first:
        first = False
        if debug:
            print(f"Words : {words}")
            print(f"Instruction : {to_solve}")
        word = to_solve.pop()
        if debug:
            print(f"Current word : {word}")
        instruction = words.get(word)
    
        match instruction[0]:
            case 'between':
                a = words.get(instruction[1])
                b = words.get(instruction[2])
                if a[0] == 'end' and b[0] == 'end' :
                    words[word] = ('end', (a[1]+b[1])//2,(a[2]+b[2])//2)
                else :
                    to_solve.add(instruction[1])
                    to_solve.add(instruction[2])
                    to_solve.add(word)
            case 'end':
                pass
            case 'from':
                a = words.get(instruction[2])
                if a[0] == 'end':
                    b = instruction[1].split(",")
                    b = (int(b[0]), int(b[1]))
                    words[word] = ('end', (a[1]+b[0]),(a[2]+b[1]))
                else:
                    to_solve.add(instruction[2])
                    to_solve.add(word)

    return words[start]


def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    if debug:
        print(f"Content : \n{content}")
    words = {}
    for line in content.splitlines():
        instruction = line.split(" is between ")

        if len(instruction) == 1:
            instruction = line.split(" is at ")
            if len(instruction) == 1:
                instruction = line.split(" is ")
                instruction[1] = instruction[1].split(" from ")
                words[instruction[0]] = ("from", instruction[1][0], instruction[1][1])
                inverse = instruction[1][0].replace("+", "*")
                inverse = inverse.replace("-", "+")
                inverse = inverse.replace("*", "-")
                words[instruction[1][1]] = ("from", inverse, instruction[0])
            else :
                coords = instruction[1].split(",")
                words[instruction[0]] = ("end", int(coords[0]), int(coords[1]))
        else :
            between = instruction[1].split(" and ")
            words[instruction[0]] = ("between", between[0], between[1])


    for start in ['SHOVEL', 'X']:
        print(f"*** Part {start} ***")
        soluce = solve_instructions(words, start, debug=debug)
        print(f"Result : {soluce}")
solve("input_example.txt", debug=True)
#solve("input.txt", debug=False)