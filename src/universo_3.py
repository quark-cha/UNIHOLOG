import numpy as np
import matplotlib.pyplot as plt

def spacetime_dependence(v_over_c):
    """
    Muestra cómo la dependencia entre tiempo y espacio
    cambia con la velocidad.
    
    Para v/c = 0: tiempo y espacio independientes (ds/dt = 0)
    Para v/c = 1: tiempo y espacio totalmente acoplados (ds/dt = 1)
    """
    v = v_over_c
    
    # Métrica de Minkowski: ds² = dt² - dx²
    # Para un objeto moviéndose a velocidad v: dx = v*dt
    # Entonces: ds² = dt² - (v*dt)² = dt²(1 - v²)
    # ds/dt = sqrt(1 - v²)
    
    ds_dt = np.sqrt(1 - v**2)
    
    # Grado de independencia: 1 - |ds/dt|
    # 0 = totalmente dependientes, 1 = totalmente independientes
    independence = 1 - abs(ds_dt)
    
    return ds_dt, independence

# Analizar para diferentes velocidades
velocities = np.linspace(0, 1, 100)
ds_dt_vals = []
independence_vals = []

for v in velocities:
    ds_dt, indep = spacetime_dependence(v)
    ds_dt_vals.append(ds_dt)
    independence_vals.append(indep)

# Graficar
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

# Relación ds/dt
ax1.plot(velocities, ds_dt_vals, 'b-', linewidth=2)
ax1.axvline(x=0, color='gray', linestyle='--', alpha=0.5)
ax1.axvline(x=1, color='gray', linestyle='--', alpha=0.5)
ax1.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
ax1.axhline(y=1, color='gray', linestyle='--', alpha=0.5)
ax1.set_xlabel('v/c')
ax1.set_ylabel('ds/dt')
ax1.set_title('Dependencia tiempo-espacio: ds/dt = √(1 - v²/c²)')
ax1.grid(True, alpha=0.3)

# Grado de independencia
ax2.plot(velocities, independence_vals, 'r-', linewidth=2)
ax2.fill_between(velocities, 0, independence_vals, alpha=0.3, color='red')
ax2.axvline(x=0, color='gray', linestyle='--', alpha=0.5, label='Reposo (v=0)')
ax2.axvline(x=1, color='gray', linestyle='--', alpha=0.5, label='Luz (v=c)')
ax2.set_xlabel('v/c')
ax2.set_ylabel('Independencia t-x')
ax2.set_title('Grado de independencia tiempo-espacio')
ax2.grid(True, alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()

print("ANÁLISIS DE LA DEPENDENCIA:")
print("-" * 50)
print("1. Para v/c = 0 (reposo):")
print("   ds/dt = 1 → tiempo y espacio SON independientes")
print("   La ecuación de Schrödinger (t como parámetro) es APROXIMACIÓN VÁLIDA")
print()
print("2. Para v/c ≈ 0.01 (objetos cotidianos):")
v = 0.01
ds_dt, indep = spacetime_dependence(v)
print(f"   ds/dt = {ds_dt:.6f}")
print(f"   Error al tratar t como independiente: {(1-ds_dt)*100:.8f}%")
print("   El error es despreciable → física clásica funciona")
print()
print("3. Para v/c → 1 (partículas relativistas):")
v = 0.99
ds_dt, indep = spacetime_dependence(v)
print(f"   ds/dt = {ds_dt:.6f}")
print(f"   Independencia t-x = {indep:.6f}")
print("   Tiempo y espacio ESTÁN ACOPLADOS")
print("   Schrödinger FALLA, se necesita Dirac/Klein-Gordon")
print()
print("4. Para v/c = 1 (fotones):")
v = 1.0
ds_dt, indep = spacetime_dependence(v)
print(f"   ds/dt = {ds_dt}")
print(f"   Independencia t-x = {indep}")
print("   TIEMPO Y ESPACIO SON LA MISMA COSA (ds=0)")
print("   No hay 'evolución temporal' separada")