import numpy as np
import matplotlib.pyplot as plt

# Constantes
r_p = 0.84118e-15  # radio protón
T_ciclo = 1.0       # normalizado a 1 para ejemplo

# Grid 3D de nodos espaciales
x = np.linspace(-r_p, r_p, 100)
y = np.linspace(-r_p, r_p, 100)
z = np.linspace(-r_p, r_p, 100)
t = np.linspace(0, T_ciclo, 50)

# Malla 4D simplificada
X, Y, Z, T = np.meshgrid(x, y, z, t)

# Función de proyección
r = np.sqrt(X**2 + Y**2 + Z**2)
phi = (2*np.pi*T/T_ciclo) + (np.sin(2*np.pi*X/r_p) + np.sin(2*np.pi*Y/r_p) + np.sin(2*np.pi*Z/r_p))

# Convertir a coordenadas cartesianas 2D para matplotlib
R = r
Theta = phi
X2D = R * np.cos(Theta)
Y2D = R * np.sin(Theta)

# Graficar ejemplo de un subconjunto
plt.figure(figsize=(6,6))
plt.scatter(X2D.flatten()[::1000], Y2D.flatten()[::1000], s=1, alpha=0.5)
plt.title("Proyección 2D holográfica de la onda 4D del protón")
plt.xlabel("X'")
plt.ylabel("Y'")
plt.axis('equal')
plt.show()
