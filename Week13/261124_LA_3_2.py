import numpy as np

A = np.array([-1, 2, 0])
B = np.array([2, 1, 3])
C = np.array([1, 1, -1])

u = B - A
v = C - A
cross_product = np.cross(u, v)
parallelogram_area = np.linalg.norm(cross_product)
triangle_area = parallelogram_area / 2

print("u =", u)
print("v =", v)
print("u × v =", cross_product)
print("평행사변형의 넓이 = {:.6f}".format(parallelogram_area))
print("삼각형의 넓이 = {:.6f}".format(triangle_area))
