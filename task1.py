import numpy as np



s = 0.5
Ms = np.array([
    [s, 0, 0, 0],
    [0, s, 0, 0],
    [0, 0, s, 0],
    [0, 0, 0, 1]
])

theta = np.radians(45)
c, s_ = np.cos(theta), np.sin(theta)

Mr = np.array([
    [ c, 0, s_, 0],
    [ 0, 1, 0, 0],
    [-s_, 0, c, 0],
    [ 0, 0, 0, 1]
])

Mt = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0.5],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])

M_model = Mt @ Mr @ Ms

print("Scaling matrix Ms:\n", Ms, "\n")
print("Rotation matrix Mr:\n", Mr, "\n")
print("Translation matrix Mt:\n", Mt, "\n")
print("Model matrix M:\n", M_model)
