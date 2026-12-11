def compute_transition_function(pattern, alphabet):
    m = len(pattern)
    delta = [{} for _ in range(m + 1)]

    for q in range(m + 1):
        for char in alphabet:
            k = min(m, q + 1)
            prefix_plus_char = pattern[:q] + char
            while k > 0 and not prefix_plus_char.endswith(pattern[:k]):
                k -= 1
            delta[q][char] = k

    return delta


def finite_automaton_matcher(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0 or m > n:
        return []

    alphabet = set(text + pattern)
    delta = compute_transition_function(pattern, alphabet)

    q = 0
    out = []

    for i in range(n):
        q = delta[q][text[i]]
        if q == m:
            out.append(i - m + 1)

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
    result = finite_automaton_matcher(text, pattern)
    print(f"Text = {text}")
    print(f"Pattern = {pattern}")
    if result:
        print("Result:", *result)
    else:
        print("Result: There are no matches")
    print("." * 30)
