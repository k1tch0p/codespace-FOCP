def area(a, b):
    return a * b
cases = [(2, 5, 10), (0, 5, 0)]
for a, b, expected in cases:
    actual = area(a, b)
    if (actual == expected):
        print(expected, end = " ")