
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a[0]) != len(b):
        return -1

    ans = []
    for r in range(len(a)):
        total = 0
        for i in range(len(a[r])):
            total += a[r][i] * b[i]
        ans.append(total)

    return ans
