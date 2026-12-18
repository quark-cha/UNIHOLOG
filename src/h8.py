import numpy as np
import matplotlib.pyplot as plt

# ==========================
# CONFIGURACIÓN PRINCIPAL
# ==========================
n_ciclos = 4
theta = np.linspace(0, 2*np.pi, 500)

# Radio exacto del protón
r_proton = 0.841e-15

# ==========================
# ONDA BASE (cicloide simplificada)
# ==========================
r_base = r_proton * (1 + 0.05*np.sin(n_ciclos * theta))  # cicloide

# ==========================
# MODOS ESPACIALES (x,y,z)
# ==========================
modos_espaciales = []
colores_esp = ['red', 'green', 'blue']
for i in range(3):
    modos_espaciales.append(r_base * (1 + 0.02*(i+1)*np.sin(n_ciclos*theta + i*np.pi/6)))

# ==========================
# MODO TEMPORAL (t)
# ==========================
modo_temporal = r_base * (1 + 0.03*np.sin(n_ciclos*theta + np.pi/4))

# ==========================
# MODOS COMBINADOS / ARMÓNICOS INTERNOS
# ==========================
modos_combinados = []
for i in range(6):
    modos_combinados.append(r_base * (1 + 0.015*np.sin(n_ciclos*theta + i*np.pi/3)))

# ==========================
# FIGURA: PROYECCIÓN 2D
# ==========================
fig, ax = plt.subplots(figsize=(8,8), subplot_kw=dict(polar=True))

# Onda base
ax.plot(theta, r_base, '--', color='black', label='Onda base n=4', alpha=0.7)

# Modos espaciales
for i, modo in enumerate(modos_espaciales):
    ax.plot(theta, modo, color=colores_esp[i], alpha=0.6, label=f'Modo espacial {i+1}')

# Modo temporal
ax.plot(theta, modo_temporal, color='orange', alpha=0.5, linewidth=2, label='Modo temporal')

# Modos combinados
for i, modo in enumerate(modos_combinados):
    ax.plot(theta, modo, color='purple', alpha=0.4, linestyle=':', label=f'Modo combinado {i+1}')

# Configuración visual
ax.set_title("Proyección 2D del protón: onda base n=4 y 22 modos internos", fontsize=14, pad=20)
ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
ax.set_rticks([])
ax.grid(False)

plt.tight_layout()
plt.show()
