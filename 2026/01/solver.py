

def solve(file_name, most_common_first=True, debug=False):
    with open(file_name, 'r') as f:
        content = f.read()
    ids = [int(x) for x in content.splitlines()]
    ids.sort()
    counts = {}
    for i in range(len(ids) - 1):
        if ids[i+1] != ids[i]:
            counts[ids[i]] = ids.count(ids[i])

    sorted_ids = sorted(counts, key=counts.get, reverse=most_common_first)  
    result = sorted_ids[0]*sorted_ids[1]*sorted_ids[2]
    if debug:
        print(f"Counts: {counts}")
        print(f'Sorted IDs by count: {sorted_ids}')
    print(f'Result: {result}')


for i, most_common_first in enumerate([True, False], start=1):
    print(f"*** Part {i} ***")
    print("*** Example ***")
    solve("input_example.txt", most_common_first=most_common_first, debug=True)
    print("*** Real ***")
    solve("input.txt", most_common_first=most_common_first)

