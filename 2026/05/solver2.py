def apply_instruction(instruction, result, debug=False):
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
    size = len(content)
    # Quand j'atteins un nombre je l'ajoute à la liste + je regarde tous les résultats atteignables avec 1 instruction supplémentaire
    intermediate_results = [0]
    while intermediate_results:
        x = intermediate_results.pop(0)
        for instruction in content:
            result = apply_instruction(instruction, x, debug=debug)
            if result < 10000 and result not in results:
                results.append(result)
                if result not in intermediate_results:
                    intermediate_results.append(result)
    results.sort()
    if debug:
        # print(f"Results: {results}")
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