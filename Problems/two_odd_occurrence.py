def find_two_odd(arr):
    xor_all = 0
    for num in arr:
        xor_all ^= num

    rightmost_set_bit = xor_all & -xor_all

    first = 0
    second = 0

    for num in arr:
        if num & rightmost_set_bit:
            first ^= num
        else:
            second ^= num

    return first, second


tests = [
    [4, 2, 4, 5, 2, 3, 3, 1],
    [12, 23, 34, 12, 12, 23, 12, 45],
    [10, 20],
    [7, 8, 7, 9, 8, 11],
]

for arr in tests:
    a, b = find_two_odd(arr)
    print(f"Array: {arr}")
    print(f"Two odd occurrences: {a}, {b}")
    print("." * 30)
