import numpy as np
import matplotlib.pyplot as plt

# =============================
# Configuración de nodos (ondas)
# =============================
# Amplitudes de las 4 ondas del protón (nodos)
nodos = np.array([1.0, 0.8, 0.6, 0.4])
# Frecuencias asociadas a cada nodo
freqs = np.array([4, 3, 2, 1])

# Tiempo de simulación (parte real y parte imaginaria)
t = np.linspace(0, 2*np.pi, 500)

# =============================
# Generación de coordenadas
# =============================
# Parte real
X_real = np.zeros_like(t)
Y_real = np.zeros_like(t)

# Parte imaginaria
X_imag = np.zeros_like(t)
Y_imag = np.zeros_like(t)

for i, amp in enumerate(nodos):
    # Parte real → ondas sinusoidales con frecuencia y amplitud
    X_real += amp * np.sin(freqs[i] * t)
    Y_real += amp * np.cos(freqs[i] * t)
    # Parte imaginaria → desfasaje π/4 multiplicado por amplitud
    X_imag += amp * np.sin(freqs[i] * t + np.pi/4)
    Y_imag += amp * np.cos(freqs[i] * t + np.pi/4)

# =============================
# Colores y transparencias
# =============================
# Parte imaginaria codificada como color (azul) y alpha
alpha = np.clip(np.sqrt(X_imag**2 + Y_imag**2)/max(np.sqrt(X_imag**2 + Y_imag**2)), 0.2, 1.0)
colors = plt.cm.viridis(alpha)  # mapa de color viridis según parte imaginaria

# =============================
# Plot 2D holográfico
# =============================
plt.figure(figsize=(8,8))
# Parte real como líneas negras
plt.plot(X_real, Y_real, color='black', linewidth=2, label="Parte real")
# Parte imaginaria como puntos coloreados
plt.scatter(X_real, Y_real, c=colors, s=20, label="Parte imaginaria (color/alpha)")

# Configuración del gráfico
plt.title("Proyección 2D holográfica del protón en universo dual complejo (++++)", fontsize=14)
plt.xlabel("X (real)")
plt.ylabel("Y (real)")
plt.axis('equal')
plt.grid(True)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig("proton_holografico_dual.png", dpi=300)
plt.show()
