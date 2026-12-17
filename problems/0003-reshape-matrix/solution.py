import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    rows, cols = len(a), len(a[0])
    new_rows, new_cols = new_shape[0], new_shape[1]
    res = [[0] * new_cols for _ in range(0, new_rows)]
    if rows * cols != new_rows * new_cols:
        return []
    
    new_i, new_j = 0, 0
    for i in range(0, rows):
        for j in range(0, cols):
            res[new_i][new_j] = a[i][j]
            # print(100, i, j, a[i][j], new_i, new_j)
            if new_j == new_cols - 1:
                new_i += 1
                new_j = 0
            else:
                new_j += 1

    return res

