def failure(pattern):
    lps = [0] * len(pattern)
    k = 0
    for j in range(1, len(pattern)):
        while k > 0 and pattern[j] != pattern[k]:
            k = lps[k - 1]
        if pattern[j] == pattern[k]:
            k += 1
        lps[j] = k
    return lps


def kmp(text, pattern):
    if not pattern or len(pattern) > len(text):
        return []

    lps = failure(pattern)
    j = 0
    out = []

    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            out.append(i - len(pattern) + 1)
            j = lps[j - 1]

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
    ("", "lbs"),
    ("lbs", ""),
]

for text, pattern in tests:
    result = kmp(text, pattern)
    print(f"Text = {text}")
    print(f"Pattern = {pattern}")
    if result:
        print("Result:", *result)
    else:
        print("Result: There are no matches")
    print("." * 30)
