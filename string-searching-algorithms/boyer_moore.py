def build_last_table(pattern):
    last = {}
    for index in range(len(pattern)):
        last[pattern[index]] = index
    return last


def boyer_moore(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0 or m > n:
        return []

    last = build_last_table(pattern)
    out = []
    shift = 0

    while shift <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            out.append(shift)
            if shift + m < n:
                shift += m - last.get(text[shift + m], -1)
            else:
                shift += 1
        else:
            bad_char = text[shift + j]
            shift += max(1, j - last.get(bad_char, -1))

    return out


tests = [
    ("lbslslbsllslbslsbb", "lbslsb"),
    ("lbsls", "lbs"),
    ("llllll", "ll"),
    ("mnpqrst", "xyz"),
    ("lbsMnp", "lbsMnp"),
    ("lbs", "lbsMnp"),
    ("lBsLbSlbs", "lbs"),
    ("LbsLbsL", "LbsL"),
    ("", "lbt"),
    ("lbt", ""),
]

for text, pattern in tests:
    result = boyer_moore(text, pattern)
    print(f"Text = {text}")
    print(f"Pattern = {pattern}")
    if result:
        print("Result:", *result)
    else:
        print("Result: There are no matches")
    print("." * 30)
