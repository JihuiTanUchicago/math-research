from fractions import Fraction


def rank(rows, modulus=None):
    matrix = [
        [Fraction(entry) if modulus is None else entry % modulus for entry in row]
        for row in rows
    ]
    pivot_row = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (i for i in range(pivot_row, len(matrix)) if matrix[i][column]), None
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        pivot_value = matrix[pivot_row][column]
        for i in range(pivot_row + 1, len(matrix)):
            if matrix[i][column] == 0:
                continue
            factor = matrix[i][column] / pivot_value if modulus is None else 1
            for j in range(column, len(matrix[i])):
                matrix[i][j] -= factor * matrix[pivot_row][j]
                if modulus is not None:
                    matrix[i][j] %= modulus
        pivot_row += 1
    return pivot_row


for dimension in range(1, 6):
    indices = range(1 << dimension)
    matrix = [[(x & y).bit_count() % 2 for y in indices] for x in indices]
    binary = rank(matrix, modulus=2)
    rational = rank(matrix)
    assert (binary, rational) == (dimension, (1 << dimension) - 1)
    print(f"r={dimension}: binary rank={binary}, rational rank={rational}")
