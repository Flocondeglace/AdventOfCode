def solve_equation(instructions, debug=False):
    result = 0
    for instruction in instructions:
        match instruction[0]:
            case "b": # bksp
                result_string = str(result)
                if len(result_string) > 1:
                    result = int(result_string[:-1])
                else:
                    result = 0
            case "*": # multiply
                result *= int(instruction[1])
            case "/": # divide
                result //= int(instruction[1])
            case "o": # octal
                result = int(oct(result).removeprefix("0o"))
            case _: # x->y
                if len(instruction)>1:
                    x = instruction[0]
                    y = instruction[3]
                    result_string = str(result)
                    result_string = result_string.replace(x,y)
                    
                    result = int(result_string)
                else : # append
                    result_string = str(result) + str(instruction)
                    result = int(result_string)
    return result

def solve_content(content, debug=False):
    results = []
    for x in content:
        for y in content:
            for z in content:
                #if debug:
                #    print(f"Solving equation with instructions: {[x,y,z]}")
                result = solve_equation([x,y,z], debug=debug)
                if result not in results:
                    results.append(result)
    results.sort()
    if debug:
        print(f"Results: {results}")
        print(f"Number of unique results: {len(results)}")
    return sum(results)


def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()

    content = content.replace("\n", "")
    content = content.replace("[", "")
    content = content.replace("]", "")
    instructions = content.split(" ")
    print(f"Instructions: {instructions}")
    result = solve_content(instructions, debug=debug)
    print(f"Final result: {result}")

print("*** Part 1 ***")
solve("input_example.txt", debug=True)
solve("input.txt", debug=False)
solve("input_gauthier.txt", debug=False)