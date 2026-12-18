import numpy as np
import matplotlib.pyplot as plt

# ==========================
# Configuración de ondas
# ==========================
n_nodos = 4
radio_base = 0.841e-15  # Radio del protón (m)
radios = np.array([radio_base*i for i in range(1, n_nodos+1)])
theta = np.linspace(0, 2*np.pi, 500)

# ==========================
# Figura
# ==========================
plt.figure(figsize=(8,8))
ax = plt.gca()
ax.set_aspect('equal')
ax.axis('off')

# Colores para cada nodo
colores = ['red', 'orange', 'yellow', 'green']

# Dibujar círculos concéntricos y flechas tangenciales
for i, R in enumerate(radios):
    x = R * np.cos(theta)
    y = R * np.sin(theta)
    ax.plot(x, y, color=colores[i], linewidth=2, label=f'Nodo {i+1}')
    
    # Flechas tangenciales (rotación interna)
    for angle in np.linspace(0, 2*np.pi, 12):
        dx = -0.05*R*np.sin(angle)
        dy = 0.05*R*np.cos(angle)
        ax.arrow(R*np.cos(angle), R*np.sin(angle), dx, dy,
                 head_width=0.02*R, head_length=0.02*R, fc='blue', ec='blue')

# Nodo temporal (T) representado por círculo central punteado
ax.plot([0], [0], 'o', color='purple', markersize=10, label='Nodo temporal T')

# Envoltura externa
circ_env = plt.Circle((0,0), radios[-1]*1.05, color='gray', fill=False, linestyle='--', linewidth=1.5, label='Confinamiento total')
ax.add_artist(circ_env)

plt.title("Protón: Ondas confinadas y rotación interna (Spin) sin pérdida de energía", fontsize=14, pad=20)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig("proton_spin_confinado.png", dpi=300)
plt.show()
