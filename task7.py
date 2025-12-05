# Task 7 - Method 1: Vertex Color Interpolation
import numpy as np

C_A = np.array([1.0, 0.0, 0.0])   # red
C_D = np.array([1.0, 1.0, 0.0])   # yellow

C_M = (C_A + C_D) / 2

print("Midpoint color (Method 1):", C_M)

#method2: Method 2: Gouraud Shading
#1. Calculate the color at vertex A using the Phong lighting model
#2. Calculate the color at vertex D using the Phong lighting model.
#3. Interpolate the color for point M
import task4 as t4
#camera space values:
    # positions
A_cs = t4.A_cs
D_cs = t4.D_cs
M_cs = t4.M_cs
    # normals
nA_cs = t4.nA_cs
nD_cs = t4.nD_cs
nM_cs = t4.nM_cs
#light position in camera space: L=normalize(light_pos−vcam​)
light_pos_cs = np.array([5.0, 5.0, 5.0])
vcam_cs = np.array([0.0, 0.0, 0.0])
L = t4.normalize(light_pos_cs - vcam_cs)

#material properties
mat_ambient = np.array([0.2, 0.2, 0.2])
mat_diffuse = np.array([0.7, 0.7, 0.7])
mat_specular = np.array([1.0, 1.0, 1.0])
n = 32 # shininess exponent

#light intensities
I = np.array([1.0, 1.0, 1.0])  

# phong model function
def phong_illumination(P, N):
    N = t4.normalize(N)
    L_dir = t4.normalize(L - P)
    V = t4.normalize(vcam_cs - P)
    R = t4.normalize(2 * np.dot(N, L_dir) * N - L_dir)

    ambient = mat_ambient * I
    diffuse = mat_diffuse * I * max(np.dot(N, L_dir), 0)
    specular = mat_specular * I * (max(np.dot(R, V), 0) ** n)

    return ambient + diffuse + specular

# -> calculate colors at vertices A and D
C_A_phong = phong_illumination(A_cs[:3], nA_cs)
C_D_phong = phong_illumination(D_cs[:3], nD_cs)

