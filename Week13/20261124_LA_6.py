import numpy as np

u = np.array([1, -1, 0], dtype=float)
v = np.array([2, -1, 2], dtype=float)

dot_product = np.dot(u, v)
norm_u = np.linalg.norm(u)
norm_v = np.linalg.norm(v)

if norm_u == 0 or norm_v == 0:
    raise ValueError("영벡터가 포함되면 각도를 정의할 수 없습니다.")

cos_theta = dot_product / (norm_u * norm_v)
cos_theta = np.clip(cos_theta, -1.0, 1.0)

theta_rad = np.arccos(cos_theta)
theta_deg = np.degrees(theta_rad)

print("내적          = {:.6f}".format(dot_product))
print("u의 길이      = {:.6f}".format(norm_u))
print("v의 길이      = {:.6f}".format(norm_v))
print("cos(theta)    = {:.6f}".format(cos_theta))
print("각도(라디안)  = {:.6f}".format(theta_rad))
print("각도(도)      = {:.6f}도".format(theta_deg))
