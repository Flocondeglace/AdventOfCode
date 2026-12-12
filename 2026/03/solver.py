def solve(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    if debug:
        print(f"Content: \n{content}")
    lines = content.splitlines()
    nb_squares = 0
    size = len(lines)
    for i in range(size):
        for j in range(size):
            if lines[i][j] == "#":
                for k in range(1, min(size-j, size-i)):
                    if lines[i][j+k] == "#" and lines[i+k][j] == "#" and lines[i+k][j+k] == "#":
                        nb_squares += 1
    print(f"Result: {nb_squares}")

def solve2(file_name, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    if debug:
        print(f"Content: \n{content}")
    lines = content.splitlines()
    nb_squares = 0
    size = len(lines)
    for i in range(size):
        for j in range(size):
            for k in range(1, min(size-j, size-i)):
                for b in range(0, k):
                    if lines[i][j+b] == "#" and lines[i+b][j+k] == "#" and lines[i+k-b][j] == "#" and lines[i+k][j+k-b] == "#":
                        nb_squares += 1
    print(f"Result: {nb_squares}")

#solve("input_example.txt", debug=True)
#solve("input_example2.txt", debug=True)
#solve("input_example3.txt", debug=True)
print("*** Part 1 ***")
solve("4.txt", debug=True)
solve("input.txt", debug=False)

print("*** Part 2 ***")
solve2("5.txt", debug=True)
solve2("input.txt", debug=False)