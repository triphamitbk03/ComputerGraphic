import numpy as np


D_ws = np.array([ 0.353553, 0.0,      -0.353553 ])
B_ws = np.array([ 0.0,      1.0,       0.707106 ])
E_ws = np.array([-0.353553, 1.0,       0.353553 ])

points_ws = {
    "D": D_ws,
    "B": B_ws,
    "E": E_ws
}

# ================================
# 2. CAMERA (eye, center, up)
# ================================
eye    = np.array([5.0, 5.0, 5.0])
center = np.array([0.0, 0.0, 0.0])
up     = np.array([0.0, 1.0, 0.0])


# ================================
# 3. Tính view matrix dựa trên gluLookAt
# ================================

def normalize(v):
    return v / np.linalg.norm(v)

# z-axis (forward)
z = normalize(eye - center)  

# x-axis (right)
x = normalize(np.cross(up, z))

# y-axis (true up)
y = np.cross(z, x)

# View rotation matrix
R = np.array([
    [x[0], x[1], x[2]],
    [y[0], y[1], y[2]],
    [z[0], z[1], z[2]]
])

# ================================
# 4. Convert world → camera space
# ================================

def world_to_camera(p):
    v = p - eye              # translate
    return R @ v             # rotate


for name, p in points_ws.items():
    cam = world_to_camera(p)
    print(f"{name} in camera space = {cam}")
