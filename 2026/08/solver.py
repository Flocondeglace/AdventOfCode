def nb_step_n(n, debug=False):
    result = int(n * (n + 1) / 2)
    if debug:
        print(result)
    return result


def find_step(x):
    n = 1
    while nb_step_n(n) < x:
        n += 1
    print(
        f"Required step for {x} is {n} with {nb_step_n(n)}, previous step : {nb_step_n(n-1)}"
    )


def solve(seed, start_pass, length_pass, debug=False):
    min_size = start_pass + length_pass
    password = seed
    print_password = seed
    step = 1
    while len(password) < min_size:
        new_password = password[step - 1 : step + step - 1]
        new_password = [x for x in new_password]
        new_password.reverse()
        print_password += "-"
        if debug:
            print(f"STEP {step} - new_password : {new_password}")
        for x in new_password:
            password += x
            print_password += x
        step += 1
        # print(f"{password}\n")
    print(print_password)
    real_password = password[start_pass - 1 : start_pass + length_pass - 1]
    print(f"Real password : {real_password}")
    return real_password


print("Part 1 ------------ ")
# assert solve("abcde", 60, 8, debug=True) == "dceacbed"
# solve("wsgmctdp", 1568, 16)


print("Part 2 ------------ ")
# assert solve("abcde", 160, 8, debug=False) == "edebcaac"
# abcdeacbaedbcea
# solve("wsgmctdp", 1568, 16)
# nb_step_n(10000000)
# find_step(10000000
# 0000060)
solve("123456789", 200, 8, debug=False)
solve("123456789", 10 + 5, 8)
find_step(60)

# 100 000 000 000 060
# a = 6 = step 1 -> 1 -> 1
# c = 7 = step 2 -> 2+(2-1)   -> 3
# b = 8 = step 2 -> 2+(2-2)   -> 2
# a = 9 = step 3 -> 3+(3-1)   -> 1
# e = 10 =step 3 -> 3+3-2     -> 5
# d = 11 = step 3 -> 3+3-3    -> 4
# b = 12 = step 4 ->          -> 2
# c = 13 = step 4 ->          -> 3
# e = 14 = step 4 ->          -> 5
# a = 15 = step 4 ->          -> 1
67345231
