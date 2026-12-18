import numpy as np
import matplotlib.pyplot as plt

# =============================
# Configuración de ondas
# =============================
n_nodos = 4
radio_base = 0.841e-15  # Radio del protón
radios = np.array([radio_base*i for i in range(1, n_nodos+1)])
theta = np.linspace(0, 2*np.pi, 500)

# Parte imaginaria simulada como fase (transparencia)
fase_imag = np.sin(2*theta) * 0.5 + 0.5  # Normalizado entre 0 y 1

# Colores por nodo
colores = ['red', 'orange', 'yellow', 'green']

# =============================
# Figura holográfica
# =============================
plt.figure(figsize=(8,8))
ax = plt.gca()
ax.set_aspect('equal')
ax.axis('off')

for i, R in enumerate(radios):
    x = R * np.cos(theta)
    y = R * np.sin(theta)
    # Parte real: línea
    ax.plot(x, y, color=colores[i], linewidth=2)
    # Parte imaginaria: puntos con transparencia
    ax.scatter(x, y, c=colores[i], alpha=fase_imag, s=15)

    # Flechas tangenciales para mostrar spin
    for angle in np.linspace(0, 2*np.pi, 12):
        dx = -0.03*R*np.sin(angle)
        dy = 0.03*R*np.cos(angle)
        ax.arrow(R*np.cos(angle), R*np.sin(angle), dx, dy,
                 head_width=0.01*R, head_length=0.01*R, fc='blue', ec='blue')

# Nodo temporal T (parte imaginaria global)
ax.plot([0], [0], 'o', color='purple', markersize=10, label='Nodo temporal T')

# Envoltura externa
circ_env = plt.Circle((0,0), radios[-1]*1.1, color='gray', fill=False, linestyle='--', linewidth=1.5, label='Confinamiento total')
ax.add_artist(circ_env)

plt.title("Protón: Ondas confinadas + rotación (Spin) en universo dual (++++)", fontsize=14)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig("proton_holografico_dual_color.png", dpi=300)
plt.show()
