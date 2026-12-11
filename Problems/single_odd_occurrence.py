def find_single_odd(arr):
    result = 0
    for num in arr:
        result ^= num
    return result


tests = [
    [4, 3, 4, 4, 4, 5, 5],
    [1, 2, 3, 2, 1],
    [7],
    [10, 10, 20, 30, 30, 20, 99],
]

for arr in tests:
    print(f"Array = {arr}")
    print(f"Single odd occurrence: {find_single_odd(arr)}")
    print("." * 30)
