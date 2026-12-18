def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:

    n = len(matrix)

    # Calculate trace
    trace = 0
    for i in range(n):
        trace += matrix[i][i]

    # Calculate determinant recursively
    def determinant(A):
        n = len(A)

        if n == 1:
            return A[0][0]

        if n == 2:
            return A[0][0]*A[1][1] - A[0][1]*A[1][0]

        det = 0

        for j in range(n):
            minor = [
                [A[i][k] for k in range(n) if k != j]
                for i in range(1, n)
            ]

            det += ((-1) ** j) * A[0][j] * determinant(minor)

        return det

    return determinant(matrix), trace