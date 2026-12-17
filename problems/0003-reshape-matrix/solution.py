import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    rows, cols = len(a), len(a[0])
    new_rows, new_cols = new_shape[0], new_shape[1]
    if rows * cols != new_rows * new_cols:
        return []
    
    res = [[0] * new_cols for _ in range(0, new_rows)]
    return np.reshape(a, new_shape)

