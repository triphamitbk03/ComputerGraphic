import numpy as np

# -------------------------------------------------------
# Object-space vertices
# -------------------------------------------------------
vertices_obj = np.array([
    [0, -1,  0],   # 0 bottom center
    [0,  1,  0],   # 1 top center
    [1, -1,  0],   # 2 A
    [-1, 1,  1],   # 3 B
    [-1,-1, -1],   # 4 C
    [1, -1,  0],   # 5 D
    [-1, 1,  0],   # 6 E
    [-1, 1, -1],   # 7 F
], dtype=float)

# Convert to homogeneous coordinates
verts_h = np.hstack([vertices_obj, np.ones((vertices_obj.shape[0],1))])



# Scale(0.5, 0.5, 0.5)
S = np.diag([0.5, 0.5, 0.5, 1])

# Rotate Y 45°
theta = np.radians(45)
c = np.cos(theta)
s = np.sin(theta)
R = np.array([
    [ c, 0,  s, 0],
    [ 0, 1,  0, 0],
    [-s, 0,  c, 0],
    [ 0, 0,  0, 1]
])

# Translate(0, 0.5, 0)
T = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0.5],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])

M = T @ R @ S
print(M)

# Apply transform
verts_ws = (M @ verts_h.T).T[:, :3]


# -------------------------------------------------------
# Print points B, D, E in world-space
# -------------------------------------------------------
B = verts_ws[3]   # [-1,1,1]
D = verts_ws[5]   # [1,-1,0]
E = verts_ws[6]   # [-1,1,0]

print("B in world space:", B)
print("D in world space:", D)
print("E in world space:", E)
