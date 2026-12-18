import math

# Constantes físicas en SI
hbar = 1.054571817e-34   # J·s
c = 299792458.0          # m/s
G_exp = 6.67430e-11      # m^3 kg^-1 s^-2 (valor experimental)

# Número de ciclos del protón
n_proton = 4

# Factor topológico teórico (por determinar)
# En unidades naturales, m_p = n / R_p, y R_p = k * ℓ_P
# k = R_p / ℓ_P = m_P / m_p ≈ 1.3e19
# Este número debe venir de la topología de H(2)
k_topologico = 1.301e19  # Estimado como m_P/m_p

# Masa de Planck calculada con G_exp
m_Planck_exp = math.sqrt(hbar * c / G_exp)  # ≈ 2.176e-8 kg

def calcular_desde_masa(m_p, mostrar=False):
    """
    Calcula los parámetros geométricos a partir de una masa de protón dada.
    Retorna: (R_VED, ℓ_P, k, G_2, m_p_predicho)
    """
    # 1. Radio VED del protón
    R_VED = n_proton * hbar / (m_p * c)
    
    # 2. Constante gravitatoria G(2) a partir de la relación de masas
    # Si m_p = (4/k) * m_P, entonces m_P = (k/4) * m_p
    # Pero m_P = sqrt(hbar c / G(2)), entonces G(2) = hbar c / m_P^2
    # Asumimos que k está dado por la topología
    m_P_estimada = (k_topologico / n_proton) * m_p
    G_2 = hbar * c / (m_P_estimada * m_P_estimada)
    
    # 3. Longitud de Planck
    ℓ_P = math.sqrt(hbar * G_2 / (c * c * c))
    
    # 4. Factor k = R_VED / ℓ_P
    k_calculado = R_VED / ℓ_P
    
    # 5. Masa del protón predicha a partir de la topología
    m_p_predicho = n_proton * hbar / (c * k_topologico * ℓ_P)
    
    if mostrar:
        print(f"  m_p = {m_p:.3e} kg")
        print(f"  R_VED = {R_VED:.3e} m")
        print(f"  G(2) = {G_2:.3e} m³/kg/s²")
        print(f"  ℓ_P = {ℓ_P:.3e} m")
        print(f"  k_calculado = {k_calculado:.3e}")
        print(f"  m_p_predicho = {m_p_predicho:.3e} kg")
        print()
    
    return R_VED, ℓ_P, k_calculado, G_2, m_p_predicho

def recursion_masa(m_p_inicial, iteraciones=10, mostrar_todo=True):
    """
    Algoritmo recursivo para converger a la masa del protón.
    """
    m_p = m_p_inicial
    
    for i in range(iteraciones):
        if mostrar_todo or i == iteraciones - 1:
            print(f"\n<hr> Iteración {i+1} <hr>")
            R_VED, ℓ_P, k_calc, G_2, m_p_pred = calcular_desde_masa(m_p, mostrar=True)
        else:
            R_VED, ℓ_P, k_calc, G_2, m_p_pred = calcular_desde_masa(m_p, mostrar=False)
        
        # Actualizar m_p con el valor predicho
        m_p = m_p_pred
        
        # Verificar convergencia
        if i > 0 and abs(m_p - m_p_anterior) / m_p < 1e-12:
            print(f"\nConvergencia alcanzada en iteración {i+1}")
            break
        
        m_p_anterior = m_p
    
    return m_p

def buscar_factor_topologico(m_p_objetivo, precision=1e-6, max_iter=100):
    """
    Determina el factor topológico k tal que la masa del protón calculada
    coincida con el valor objetivo.
    """
    # Masa de Planck
    m_P = math.sqrt(hbar * c / G_exp)
    
    # k = m_P / m_p_objetivo * n_proton
    k_busqueda = (m_P / m_p_objetivo) * n_proton
    
    print(f"Buscando k para m_p = {m_p_objetivo:.3e} kg")
    print(f"m_P = {m_P:.3e} kg")
    print(f"k buscado = {k_busqueda:.3e}")
    print()
    
    return k_busqueda

# Valor experimental de la masa del protón
m_p_exp = 1.672621923e-27  # kg

print("=" * 60)
print("RECURSIÓN GEOMÉTRICA PARA DETERMINAR LA MASA DEL PROTÓN")
print("=" * 60)

print("\n1. Determinando el factor topológico k a partir del valor experimental")
k_optimo = buscar_factor_topologico(m_p_exp)

print("\n2. Configurando el algoritmo con k = {:.3e}".format(k_optimo))

# Actualizar k_topologico global
k_topologico = k_optimo

# Usar un valor inicial cualquiera (por ejemplo, 1e-25 kg)
print("\n3. Ejecutando recursión desde un valor inicial arbitrario (1e-25 kg)")
m_p_final = recursion_masa(1e-25, iteraciones=15, mostrar_todo=False)

print("\n" + "=" * 60)
print("RESULTADO FINAL")
print("=" * 60)
print(f"Masa del protón calculada: {m_p_final:.4e} kg")
print(f"Masa del protón experimental: {m_p_exp:.4e} kg")
print(f"Error relativo: {abs(m_p_final - m_p_exp) / m_p_exp * 100:.8f} %")
print("=" * 60)

print("\n4. Verificación de consistencia")
R_VED, ℓ_P, k_calc, G_2, _ = calcular_desde_masa(m_p_final, mostrar=True)

print("\nObservaciones:")
print(f"- El factor topológico k = {k_calc:.3e} es el que determina la escala")
print(f"- G(2) calculado = {G_2:.3e} m³/kg/s²")
print(f"- G(2) experimental = {G_exp:.3e} m³/kg/s²")
print(f"- Error en G: {abs(G_2 - G_exp)/G_exp*100:.6f} %")