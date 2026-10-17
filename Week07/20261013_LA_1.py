from fractions import Fraction

def print_matrix(M):
    for row in M:
        coefficients = " ".join("{:>6}".format(str(v)) for v in row[:-1])
        print("[{} | {:>6}]".format(coefficients, str(row[-1])))
    print()

M = [
    [0, -1, -1, 1, 0],
    [1, 1, 1, 1, 6],
    [2, 4, 1, -2, -1],
    [3, 1, -2, 2, 3],
]

M = [[Fraction(v) for v in row] for row in M]
n = len(M)

print("초기 첨가행렬")
print_matrix(M)

for col in range(n):
    pivot_row = next(
        (r for r in range(col, n) if M[r][col] != 0),
        None
    )

    if pivot_row is None:
        raise ValueError("유일한 해가 없습니다.")

    if pivot_row != col:
        M[col], M[pivot_row] = M[pivot_row], M[col]
        print("R{} ↔ R{}".format(col + 1, pivot_row + 1))
        print_matrix(M)

    pivot = M[col][col]
    M[col] = [v / pivot for v in M[col]]

    print("R{} ← R{} / ({})".format(col + 1, col + 1, pivot))
    print_matrix(M)

    for r in range(n):
        if r == col:
            continue

        factor = M[r][col]

        if factor != 0:
            M[r] = [
                M[r][c] - factor * M[col][c]
                for c in range(n + 1)
            ]

            print("R{} ← R{} - ({}) × R{}".format(r + 1, r + 1, factor, col + 1))
            print_matrix(M)

print("최종 해")
for i in range(n):
    print("x{} = {}".format(i + 1, M[i][-1]))
