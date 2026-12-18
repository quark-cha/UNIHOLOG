import numpy as np
import matplotlib.pyplot as plt

# Nodos amplitudes del protón (a,b,c,d)
nodos = np.array([1.0, 0.8, 0.5, 0.3])  # ejemplo: amplitudes de ondas
primos = [2,3,5,7,11,13,17,19]         # primos que asignamos a dimensiones

# Función que genera las dimensiones combinando primos
def generar_dimensiones(nodos, primos):
    dim = []
    for i in range(4):  # 4 dimensiones: x,y,z,T
        s = 0
        for j, n in enumerate(nodos):
            p1 = primos[2*j]
            p2 = primos[2*j+1]
            s += (p1 + p2) * n * (i+1)  # coeficiente según dimensión
        dim.append(s)
    return dim

# Generar coordenadas a lo largo de un ciclo temporal
coords = []
for t in np.linspace(0, 2*np.pi, 200):
    nodos_t = nodos * np.sin(t)  # modulamos amplitud en el tiempo
    dims = generar_dimensiones(nodos_t, primos)
    coords.append(dims)

coords = np.array(coords)

# Proyección 2D: combinamos dimensiones de manera holográfica
X = coords[:,0] - coords[:,1]
Y = coords[:,2] - coords[:,3]

# Colores según nodos espaciales
colors = np.zeros((len(X),3))
colors[:,0] = nodos[0] / sum(nodos)  # rojo ~ nodo a
colors[:,1] = nodos[1] / sum(nodos)  # verde ~ nodo b
colors[:,2] = nodos[2] / sum(nodos)  # azul ~ nodo c

# Transparencia según amplitud combinada
alpha = np.clip(np.abs(coords[:,0]) + np.abs(coords[:,1]) + np.abs(coords[:,2]), 0.1, 1.0)

# Plot
plt.figure(figsize=(6,6))
plt.scatter(X, Y, c=colors, alpha=alpha, s=15)
plt.plot(X, Y, color='black', alpha=0.2)
plt.title("Proyección 2D holográfica del protón (codificación por primos)")
plt.xlabel("X'")
plt.ylabel("Y'")
plt.axis('equal')
plt.grid(True)
plt.tight_layout()
plt.savefig("proton_holografico_primos.png", dpi=300)
plt.show()
