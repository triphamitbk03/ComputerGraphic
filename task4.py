import numpy as np

###### task4
def normalize(v):
    return v / np.linalg.norm(v)


A_obj = np.array([1.0, -1.0, 0.0, 1.0])  
D_obj = np.array([1.0,  1.0, 0.0, 1.0])


import task1 as t1
M_model = t1.M_model
import tassk2 as t2
M_view = t2.Mv


M_mv = M_view @ M_model

# Task 4: Transform A and D
# 1 Object space
A_os = A_obj
D_os = D_obj

# 2 World space
A_ws = M_model @ A_obj
D_ws = M_model @ D_obj

# 3 Camera space
A_cs = M_view @ A_ws
D_cs = M_view @ D_ws

# 4) Clip space 
fov = 45
aspect = 1200/800
near, far = 0.1, 100.0

t = 1 / np.tan(np.radians(fov)/2)

M_proj = np.array([
    [t/aspect, 0, 0, 0],
    [0, t, 0, 0],
    [0, 0, -(far+near)/(far-near), -(2*far*near)/(far-near)],
    [0, 0, -1, 0]
])

A_clip = M_proj @ A_cs
D_clip = M_proj @ D_cs



np.set_printoptions(precision=6, suppress=True)

print("\nA in Object Space:", A_os[:3])
print("A in World Space :", A_ws[:3])
print("A in Camera Space:", A_cs[:3])
print("A in Clip Space  :", A_clip)

print("\nD in Object Space:", D_os[:3])
print("D in World Space :", D_ws[:3])
print("D in Camera Space:", D_cs[:3])
print("D in Clip Space  :", D_clip)




####### task 5
M_obj = (A_obj + D_obj) / 2

M_ws = (A_ws + D_ws) / 2

M_cs = (A_cs + D_cs) / 2

M_clip = (A_clip + D_clip) / 2

print("\nMidpoint M in Object Space:", M_obj[:3])
print("Midpoint M in World Space :", M_ws[:3])
print("Midpoint M in Camera Space:", M_cs[:3])
print("Midpoint M in Clip Space  :", M_clip)    


#### task6: 
# vA​=(1,−1,0) -> (vx​,0,vz​) = (1,0,0)
# vD​=(1,1,0) -> (vx​,0,vz​) = (1,0,0)
# vM​=(1,0,0) -> (vx​,0,vz​) = (1,0,0)
nA_obj = normalize(np.array([1.0, 0.0, 0.0]))
nD_obj = normalize(np.array([1.0, 0.0, 0.0]))
nM_obj = normalize(np.array([1.0, 0.0, 0.0]))

M3 = M_mv[:3, :3]

NormalMatrix = np.linalg.inv(M3).T


nA_cs = normalize(NormalMatrix @ nA_obj)
nD_cs = normalize(NormalMatrix @ nD_obj)
nM_cs = normalize(NormalMatrix @ nM_obj)
 







