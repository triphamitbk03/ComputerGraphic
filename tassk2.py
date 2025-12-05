import numpy as np

eye = np.array([5.0, 5.0, 5.0])
center = np.array([0.0, 0.0, 0.0])
up = np.array([0.0, 1.0, 0.0])

def normalize(v):
    return v / np.linalg.norm(v)

# forward vector
f = normalize(center - eye)

# Step 2: right vector
r = normalize(np.cross(up, f))

# recomputed up vector
u = np.cross(f, r)

# View matrix
Mv = np.array([
    [r[0], r[1], r[2], -np.dot(r, eye)],
    [u[0], u[1], u[2], -np.dot(u, eye)],
    [-f[0], -f[1], -f[2], np.dot(f, eye)],
    [0, 0, 0, 1]
])

print("Forward f =", f)
print("Right   r =", r)
print("Up      u =", u)
print("\nView matrix Mv:\n", Mv)

#task3:
import task1 as t1
M_mv = Mv @ t1.M_model
print("\nModel-View matrix M_mv:\n", M_mv)

