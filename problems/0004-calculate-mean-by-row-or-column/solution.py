def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    rows, cols = len(matrix), len(matrix[0])
    col_mean, row_mean = [0] * cols, [0] * rows
    row_sum, col_sum = 0, 0
    for i in range(rows):
        for j in range(cols):
            col_mean[j] += matrix[i][j]
            row_mean[i] += matrix[i][j]

    for i in range(cols):
        col_mean[i] /= rows

    for i in range(rows):
        row_mean[i] /= cols
    
    if mode == 'column':
        return col_mean
    else:
        return row_mean

