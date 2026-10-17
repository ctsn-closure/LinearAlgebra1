from fractions import Fraction

def print_matrix(M):
    for row in M:
        left = " ".join("{:>5}".format(str(v)) for v in row[:-1])
        print("[{} | {:>5}]".format(left, str(row[-1])))
    print()

M = [
    [1, -2, 1, 0],
    [0, 2, -8, 8],
    [-4, 5, 9, -9],
]

M = [[Fraction(v) for v in row] for row in M]

print("1. 초기 첨가행렬")
print_matrix(M)

M[2] = [M[2][j] + 4 * M[0][j] for j in range(4)]

print("2. R3 ← R3 + 4R1")
print_matrix(M)

M[1] = [v / 2 for v in M[1]]

print("3. R2 ← R2 / 2")
print_matrix(M)

M[2] = [M[2][j] + 3 * M[1][j] for j in range(4)]

print("4. R3 ← R3 + 3R2 : 삼각형 형태 완성")
print_matrix(M)

n = 3
x = [Fraction(0) for _ in range(n)]

print("5. 후진 대입")

for i in range(n - 1, -1, -1):
    known = sum(M[i][j] * x[j] for j in range(i + 1, n))
    x[i] = (M[i][-1] - known) / M[i][i]
    print("x{} = {}".format(i + 1, x[i]))

print("\n최종 결과")
for i, value in enumerate(x, start=1):
    print("x{} = {}".format(i, value))
