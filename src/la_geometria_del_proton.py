import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ===========================
# CONFIGURACIÓN GLOBAL
# ===========================
OUTPUT_DIR = Path("./img")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Constantes físicas
h = 6.62607015e-34       # J·s
c = 299792458             # m/s
mp = 1.67262192369e-27    # kg, masa protón
re = 5.29177210903e-11    # Radio de Bohr

# Proton: cálculo determinista de su radio
lambda_p = h / (mp * c)
r_p = 2 * lambda_p / np.pi  # Radio exacto
n_ciclos = 4                 # 4 ciclos completos

# ===========================
# FIGURA 1: Protón con 4 ciclos
# ===========================
theta = np.linspace(0, 2*np.pi, 1000)
r_base = r_p * np.ones_like(theta)

plt.figure(figsize=(6,6))
ax = plt.subplot(111, polar=True)
ax.plot(theta, r_base, '--', color='blue', label="Radio exacto del protón")

# Ondas radiales sobre los 4 ciclos
for k in range(1, n_ciclos + 1):
    ax.plot(theta, r_base * (k/n_ciclos), color='red', alpha=0.8, label=f"Ciclo {k}" if k==1 else "")

ax.set_title("Protón - 4 ciclos completos (confinamiento VED)", pad=20)
ax.legend(loc='upper right')
plt.savefig("protón_4_ciclos.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

# ===========================
# FIGURA 2: Protón y electrón lado a lado (holografía 2D)
# ===========================
theta = np.linspace(0, 2*np.pi, 1000)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16,8), subplot_kw=dict(projection='polar'))

# -- Protón
r_proton = np.full_like(theta, r_p)
ax1.plot(theta, r_proton, '--', color='blue', linewidth=2, label='Radio protón')
ax1.set_title("Protón - Escala femtométrica", fontsize=12)
ax1.set_rticks([])
ax1.grid(False)
ax1.legend(loc='upper right')

# -- Electrón
r_electron = np.full_like(theta, re)
ax2.plot(theta, r_electron, '--', color='green', linewidth=2, label='Radio orbital electrón')
ax2.set_title("Electrón - Escala atómica", fontsize=12)
ax2.set_rticks([])
ax2.grid(False)
ax2.legend(loc='upper right')

plt.suptitle("Protón y Electrón - Proyección 2D (holografía)", fontsize=16, y=0.95)
plt.tight_layout(pad=3.0)
plt.savefig("protón_electrón_2D.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

# ===========================
# FIGURA 3: Tabla conceptual 22 grados de libertad
# ===========================
fig, ax = plt.subplots(figsize=(14,6))
ax.axis('off')

tabla_datos = [
    ["Concepto", "Descripción"],
    ["Ciclos del protón", "4 ciclos completos de onda determinista"],
    ["Grados internos de libertad", "22 modos armónicos internos"],
    ["Tiempo propio", "dt' → 0 (congelado)"],
    ["Espacio propio", "ds' → 0 (congelado)"],
    ["Proyección", "Observables son solo proyección holográfica 2D/3D"],
]

tabla = ax.table(cellText=tabla_datos, loc='center', cellLoc='center', colWidths=[0.3,0.7])
tabla.auto_set_font_size(False)
tabla.set_fontsize(12)
tabla.scale(1, 2)

plt.title("Conceptos clave: Protón y 22 grados de libertad internos", fontsize=14, pad=20)
plt.savefig("tabla_22_grados.png", dpi=300, bbox_inches='tight')
plt.show()
plt.close()

print(f"Todas las figuras generadas en: {OUTPUT_DIR.resolve()}")
