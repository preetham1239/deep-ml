def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    res = []
    na, nb = len(a), len(b)

    if na != nb:
        return -1

    for i in range(na):
        res.append(a[i] + b[i])
    return res