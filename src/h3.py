import numpy as np
import matplotlib.pyplot as plt

# Constantes
r_p = 0.84118e-15
T_ciclo = 1.0

# Grid simplificado
x = np.linspace(-r_p, r_p, 50)
y = np.linspace(-r_p, r_p, 50)
z = np.linspace(-r_p, r_p, 50)
t = np.linspace(0, T_ciclo, 20)

X, Y, Z, T = np.meshgrid(x, y, z, t)

# Proyección 2D
r = np.sqrt(X**2 + Y**2 + Z**2)
phi = (2*np.pi*T/T_ciclo) + (np.sin(2*np.pi*X/r_p) + np.sin(2*np.pi*Y/r_p) + np.sin(2*np.pi*Z/r_p))

X2D = r * np.cos(phi)
Y2D = r * np.sin(phi)

# Normalizar nodos espaciales para usar como alpha
alpha = (np.abs(X) + np.abs(Y) + np.abs(Z)) / (3*r_p)
alpha = np.clip(alpha, 0.1, 1.0)  # evitar alpha=0 total

# Colores según nodo dominante
colors = np.zeros(X.shape + (3,))
colors[...,0] = np.abs(X)/r_p       # rojo ~ X
colors[...,1] = np.abs(Y)/r_p       # verde ~ Y
colors[...,2] = np.abs(Z)/r_p       # azul ~ Z

# Flatten para matplotlib
X2D_flat = X2D.flatten()
Y2D_flat = Y2D.flatten()
colors_flat = colors.reshape(-1,3)
alpha_flat = alpha.flatten()

# Plot
plt.figure(figsize=(6,6))
plt.scatter(X2D_flat, Y2D_flat, c=colors_flat, alpha=alpha_flat, s=5)
plt.title("Proyección 2D holográfica del protón con nodos espaciales codificados")
plt.xlabel("X'")
plt.ylabel("Y'")
plt.axis('equal')
plt.show()

