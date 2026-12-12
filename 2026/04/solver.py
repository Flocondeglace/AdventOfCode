def is_sequence_equal(line, sequence, debug=False):
    # print(f"Checking if sequence is equal - Line : {line}, Sequence: {sequence}")
    size = len(sequence)
    filled_sequence = sequence.copy()
    for i in range(len(line)):
        x = line[i]
        if x != "?" and filled_sequence[i%size] == "?":
            filled_sequence[i%size] = x
        if x != "?" and x != filled_sequence[i%size] :
            # print(f"Is sequence equal - Filled sequence: {filled_sequence} False")
            return False 
    # print(f"is_sequence_equal - Line : {line}")
    if debug:
        print(f"is_sequence_equal - Filled sequence: {filled_sequence} True")
    return True

def print_min_seq(line, debug=False):
    size = len(line)
    sequence = [line[0]]
    for i in range(1, size):
        if is_sequence_equal(line, sequence, debug=debug):
            return sequence
        sequence.append(line[i])
    return sequence

def solve_content(content, debug=False):
    if debug:
        print(f"Content: \n{content}")
    result = 0
    lines = content.splitlines()
    for line in lines:
        if debug:
            print(f"Processing line: {line}")
        sequence = print_min_seq(line, debug=debug)
        length = len(sequence)
        if debug:
            print(f"Found sequence: {sequence}")
            print(f"Length of the sequence: {length}")
        result += length

    print(f"Final result: {result}")

def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    solve_content(content, debug=debug)


def solve2(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    solve_content(content.replace("\n", ""), debug=debug)

print("*** Part 1 ***")
solve("input_example.txt", debug=True)
solve("input.txt", debug=False)

print("*** Part 2 ***")
solve2("input_example2.txt", debug=True)
solve2("input.txt", debug=False)