import numpy as np

u = np.array([1, 2, 3])
v = np.array([-4, 3, 5])

norm_u = np.linalg.norm(u)
norm_v = np.linalg.norm(v)

difference = v - u
distance = np.linalg.norm(difference)

print("u의 길이 = {:.6f}".format(norm_u))
print("v의 길이 = {:.6f}".format(norm_v))
print("v - u =", difference)
print("각 성분의 제곱 =", difference ** 2)
print("두 벡터의 거리 = {:.6f}".format(distance))
