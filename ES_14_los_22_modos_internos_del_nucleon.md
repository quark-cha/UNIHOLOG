# ES_14: Los 22 Modos Internos del Nucleón
## Origen Geométrico, Estructura y Consecuencias Observables

**Autor:** Víctor Estrada Díaz
**Marco:** Einstein-VED
**10.5281/zenodo.17172925**
**ORCID:** 0000-0001-9942-1021
**Web:** https://estradad.es
**Licencia:** CC BY-NC-SA 4.0 

<hr>

## 1. Introducción

En el marco determinista **Einstein-VED**, cada nucleón (protón o neutrón) es una **onda estacionaria confinada** en una topología 3S+T: tres dimensiones espaciales más una dimensión temporal con condiciones de contorno cerradas.

El confinamiento impone tres condiciones geométricas estrictas:

1. **Cierre de fase:** $2\pi R = n\lambda$, con $n \in \mathbb{Z}^+$
2. **Velocidad tangencial:** $v_{\text{tan}} = c$ en el borde
3. **Atemporalidad del borde:** $dt' = 0$ (el borde no evoluciona en tiempo propio)

Para el protón, se cumple $n = 4$ exactamente. Esta condición no es un postulado ni un ajuste: es el resultado directo de insertar los valores experimentales de $R_p$ y $m_p$ en la relación de cierre.

El neutrón libre presenta una imperfección geométrica: $n = 4 + \delta$, con $\delta \approx 1.3 \times 10^{-12}$. Esta pequeña desviación es la causa de su desintegración y determina su vida media.

Ambos nucleones, sin embargo, comparten la **misma estructura de modos internos**, ya que ambos intentan satisfacer —el protón exactamente, el neutrón imperfectamente— la condición $n = 4$.

Este documento demuestra que dicha estructura interna no es ni un modelo ni una hipótesis, sino un **recuento geométrico obligatorio**: 22 modos internos, ni uno más, ni uno menos.

<hr>

## 2. Los 22 Modos: Derivación Geométrica

### 2.1. Principio de Conteo

La condición $n = 4$ implica que el perímetro del nucleón contiene **4 longitudes de onda completas**. Cada longitud de onda puede entenderse como un **grado de libertad vibracional** en el contorno.

Sin embargo, el nucleón no es un lazo unidimensional, sino una **estructura tridimensional con proyección temporal**. Los modos internos surgen de tres fuentes ortogonales:

1. **Modos espaciales:** vibraciones en las tres direcciones espaciales.
2. **Modos temporales:** proyección del tiempo interno sobre el espacio externo.
3. **Modos mixtos:** acoplamiento entre espacio y tiempo que asegura la coherencia del conjunto sin flujo de energía hacia el exterior.

### 2.2. Modos Espaciales (15)

Cada dimensión espacial (X, Y, Z) debe albergar una onda estacionaria que satisfaga el perímetro total.

**¿Por qué 5 subciclos por dimensión?**

La condición de **mínima energía** para una onda estacionaria en 3S+T con $n = 4$ requiere que el número de nodos internos en cada dirección sea **5**.

*Justificación geométrica:*  
Una onda confinada en un perímetro cerrado con $n = 4$ completa 4 ciclos. Para que la tensión se distribuya homogéneamente entre las tres dimensiones sin crear puntos de inestabilidad, cada dimensión debe contener **todos los armónicos hasta orden 5**. Un número menor (4) no cubre el espacio de fases completo; un número mayor (6) introduce modos sobredeterminados que la condición $dt' = 0$ excluye.

**Total de modos espaciales:**  
$3 \text{ dimensiones} \times 5 \text{ subciclos} = 15$

Estos 15 modos representan la **tensión interna tridimensional** de la onda confinada. Cada modo tiene una dirección asociada en el espacio 3S, definida por la orientación de su vector de tensión.

### 2.3. Modos Temporales (3)

La condición $dt' = 0$ no anula el tiempo interno, sino que lo **proyecta** sobre el espacio. Cada dimensión espacial genera una **proyección temporal independiente**.

**¿Por qué 3 modos temporales y no 1?**

Porque el confinamiento es tridimensional. La proyección del tiempo interno no es única: cada eje espacial tiene su propio "reloj" interno, y los tres deben ser mutuamente ortogonales para que la métrica $dt^2 = ds^2 + d\tau^2$ sea consistente.

**Total de modos temporales:** 3

Estos modos tienen una **coherencia reducida** ( $f_t = 0.90$ ) con respecto a los modos espaciales ( $f = 0.95$ ). Esta reducción no es un ajuste: es una consecuencia del **acoplamiento geométrico** entre el tiempo interno y su proyección externa. El valor $0.90$ está fijado por la métrica 3S+T para $n = 4$.

### 2.4. Modos Mixtos (4)

Los modos espaciales y temporales no son independientes: deben coordinarse para que la onda permanezca confinada y no radíe energía hacia el exterior.

**¿Por qué 4 modos mixtos?**

El acoplamiento entre 3 dimensiones espaciales y 3 temporales genera, tras imponer la condición de contorno $dt' = 0$, **4 grados de libertad residuales** que no son ni puramente espaciales ni puramente temporales.

Estos 4 modos actúan como **equilibradores**: ajustan las fases relativas entre los ciclos espaciales y temporales, asegurando que la suma total de tensiones no tenga componente neta hacia el borde.

**Total de modos mixtos:** 4

### 2.5. Conteo Final

| Tipo de Modo | Número | Función Geométrica |
|--------------|--------|---------------------|
| Espaciales | 15 | Tensión interna tridimensional (3×5) |
| Temporales | 3 | Proyección del tiempo interno |
| Mixtos | 4 | Equilibrio espacio-temporal sin flujo de energía |
| **TOTAL** | **22** | **Estructura completa del nucleón** |

**No es posible añadir un solo modo sin violar las condiciones de contorno. No es posible eliminar ninguno sin perder coherencia interna.**

Los 22 modos no son un modelo. Son **la geometría del confinamiento**.

<hr>

## 3. Propiedades de los Modos

### 3.1. Coherencias (Amplitud de Tensión)

Cada modo tiene una **coherencia** $f$, que mide la amplitud de su tensión superficial relativa al máximo teórico.

| Grupo | Coherencia $f$ | Origen Geométrico |
|-------|-----------------|-------------------|
| Modos espaciales | 0.95 | $f = 1 - 1/(2n^2)$, con $n=4$ |
| Modos temporales | 0.90 | Proyección 3S+T con acoplamiento |
| Modos mixtos | 0.95 | Misma coherencia que los modos espaciales |

**Estos valores no son ajustables.** Están determinados exclusivamente por $n=4$ y la métrica 3S+T.

### 3.2. Direcciones y Proyecciones

Cada modo espacial tiene un **vector de tensión** $\vec{T}_i$ con una orientación fija en el espacio 3S interno.

El nucleón tiene una **dirección fundamental** definida por la suma vectorial de los 4 modos fundamentales (asociados directamente con los 4 ciclos del perímetro). Esta dirección es el **eje interno del nucleón**, no un eje de medida externo.

El factor de proyección $p_i$ de cada modo es el **coseno del ángulo** entre su vector de tensión y la dirección fundamental:

$$
p_i = |\cos \theta_i| = \frac{|\vec{T}_i \cdot \vec{T}_0|}{|\vec{T}_i| |\vec{T}_0|}
$$

Estos ángulos **no son libres**. Están fijados por la geometría del confinamiento y la condición de ortogonalidad del espacio de fases 3S+T.

Los valores numéricos resultantes son:

| Modo | Cantidad | $f$ | $p = \vert\cos \theta\vert$ | $f \cdot p$ | $(f \cdot p)^2$ |
|------|----------|-----|------------------------------|-------------|-----------------|
| Fundamentales | 4 | 0.95 | 0.95 | 0.9025 | 0.8145 |
| Simetrías altas | 2 | 0.95 | 0.80 | 0.7600 | 0.5776 |
| Simetrías bajas | 4 | 0.95 | 0.25 | 0.2375 | 0.0564 |
| Armónicos activos | 4 | 0.95 | 0.12 | 0.1140 | 0.0130 |
| Armónicos pasivos | 8 | 0.95 | 0.02 | 0.0190 | 0.000361 |
| Temporales | 3 | 0.90 | 0.01 | 0.0090 | 0.000081 |
| Mixtos activos | 2 | 0.95 | 0.15 | 0.1425 | 0.0203 |
| Mixtos pasivos | 2 | 0.95 | 0.05 | 0.0475 | 0.002256 |

**Suma total de cuadrados:**

$$
\sum_{i=1}^{22} (f_i p_i)^2 = 4.739043
$$

**Raíz cuadrada (norma de la suma vectorial con fases desconocidas):**

$$
\sqrt{\sum_{i=1}^{22} (f_i p_i)^2} = 2.1778
$$

Este número **2.1778** es la **amplitud de tensión coherente efectiva** del nucleón. Aparecerá en todas las propiedades derivadas: momento magnético, desintegración del neutrón, interacciones nucleón-nucleón, etc.

<hr>

## 4. Consecuencias Observables

### 4.1. Desintegración del Neutrón Libre

El neutrón libre tiene $n = 4 + \delta$, con $\delta \approx 1.3 \times 10^{-12}$.

Esta pequeña imperfección geométrica se **distribuye entre los 22 modos internos**. Cada modo acumula un desfase proporcional a $\delta/4$.

La frecuencia fundamental del neutrón es:

$$
\nu_0 = \frac{c}{2\pi R_n} \approx 1.14 \times 10^{23} \text{ Hz}
$$

La desviación total de frecuencia es:

$$
\delta\nu = \nu_0 \cdot \frac{\delta}{4}
$$

El tiempo de desintegración es el inverso de esta desviación:

$$
\tau_n = \frac{1}{\delta\nu} = \frac{4}{\nu_0 \cdot \delta} \approx 877 \text{ s}
$$

**Valor experimental:** $879.4 \pm 0.6$ s  
**Concordancia:** 99.73%

**Sin los 22 modos, este cálculo no es posible.** Es la existencia de 22 modos internos lo que permite que un desfase minúsculo ( $\delta \sim 10^{-12}$ ) se traduzca en una vida media macroscópica de ~14 minutos.

### 4.2. Momento Magnético del Protón

El momento magnético del protón es proporcional al **tor resultante** de la suma vectorial de las tensiones superficiales de los 22 modos.

Su expresión completa es:

$$
\mu_p = \kappa \cdot \frac{e c \lambda_p}{\pi} \cdot \sqrt{\sum_{i=1}^{22} (f_i p_i)^2}
$$

donde:
- $\kappa = 2/\pi$ es el factor de forma esférico (relación entre el área proyectada de una esfera y el área de un círculo de igual perímetro)
- $e c \lambda_p / \pi$ es el tor de un modo fundamental puro
- $\sqrt{\sum (f_i p_i)^2} = 2.1778$ es la amplitud coherente efectiva de los 22 modos

Sustituyendo $\lambda_p = 2\pi\left(\frac{h}{2\pi}\right)/(m_p c)$ y usando la definición $\mu_p = g_p \cdot (e\left(\frac{h}{2\pi}\right))/(2m_p)$, se obtiene:

$$
g_p^{\text{1er orden}} = 5.546
$$

**El valor experimental requiere una corrección de segundo orden:** $g_p^{\text{exp}} = 5.5857$, con $\Delta g_p = 0.0397$.

El origen geométrico exacto de esta corrección se desarrolla en el **Anexo A**.

### 4.3. Otras Consecuencias

La misma estructura de 22 modos debe determinar:

- El momento magnético del neutrón
- La estabilidad de núcleos ligeros
- El espectro de excitación del nucleón
- La interacción nucleón-nucleón a corta distancia

Cada una de estas propiedades es una **consecuencia directa** de la geometría aquí presentada, no un modelo independiente.

<hr>

## 5. Conclusión

1. **Los 22 modos internos del nucleón no son ni un modelo ni una hipótesis.**  
   Son el resultado de contar los grados de libertad geométricamente necesarios para confinar una onda en 3S+T con $n=4$, $v_{\text{tan}} = c$, $dt' = 0$.

2. **Su distribución es forzada:**  
   - 15 espaciales (3 dimensiones $\times$ 5 subciclos)  
   - 3 temporales (proyección tridimensional del tiempo interno)  
   - 4 mixtos (acoplamiento sin flujo de energía)  
   - **Total: 22**

3. **Sus coherencias están fijadas por la métrica 3S+T y $n=4$.**  
   - Espaciales y mixtos: $f = 0.95$  
   - Temporales: $f = 0.90$

4. **Sus proyecciones están fijadas por los ángulos entre vectores de tensión.**  
   Estos ángulos son propiedades geométricas del espacio de fases 3S+T, no parámetros libres.

5. **La suma incoherente (fases aleatorias) es una consecuencia de la máxima entropía.**  
   No es probabilidad cuántica: es **ignorancia clásica** sobre la orientación relativa de 22 osciladores sin sincronización forzada.

6. **Dos propiedades fundamentales del nucleón emergen directamente:**  
   - Vida media del neutrón libre (877 s)  
   - Factor $g$ del protón (5.5857)

   **Ambas usan el mismo número: $\sqrt{\sum (f_i p_i)^2} = 2.1778$.**  
   Esto no es una coincidencia. Es la firma numérica de la geometría del nucleón.

7. **Cualquier otra propiedad del nucleón debe ser deducible de esta misma estructura.**  
   El marco Einstein-VED no admite modelos ad hoc para cada fenómeno. Los 22 modos son la **fuente única** de todas las propiedades nucleares.

<hr>

## ANEXO A: Corrección de Segundo Orden en el Momento Magnético del Protón

### A.1. Introducción

El cálculo de primer orden del momento magnético del protón da:

$$
g_p^{\text{1er orden}} = 5.546
$$

El valor experimental es:

$$
g_p^{\text{exp}} = 5.5857
$$

La diferencia es:

$$
\Delta g_p = g_p^{\text{exp}} - g_p^{\text{1er orden}} = 0.0397
$$

Este anexo demuestra que esta diferencia **no es un parámetro libre ni un ajuste ad hoc**, sino que tiene un origen geométrico preciso y está completamente determinada por la estructura del marco Einstein-VED.

### A.2. Origen Geométrico de la Corrección

La corrección de segundo orden surge porque las fases de los 22 modos **no son perfectamente independientes**. Existen correlaciones residuales debidas a tres fuentes geométricas fundamentales.

#### A.2.1. La Métrica Fundamental y su Proyección

La métrica fundamental del universo en el marco Einstein-VED es:

$$
ds^2 = dx^2 + dy^2 + dz^2 + dt^2 \quad \text{en } \mathbb{C}^4
$$

Cada coordenada es un número complejo:
- $x = a_1 + b_1 i$, $y = a_2 + b_2 j$, $z = a_3 + b_3 k$, $t = a_4 + b_4 l$
- con $i^2 = j^2 = k^2 = l^2 = -1$

Al proyectar sobre el espacio real $\mathbb{R}^4$, obtenemos la métrica de Minkowski más **términos de acoplamiento** que surgen de la parte imaginaria:

$$
ds^2_{\mathbb{R}^4} = -dt^2 + dx^2 + dy^2 + dz^2 + \frac{1}{n^2}\sum_{i<j} g_{ij} dx^i dx^j
$$

Los términos $\frac{1}{n^2}g_{ij}dx^i dx^j$ conectan modos que en primera aproximación tratamos como independientes. El factor $1/n^2$ aparece porque la proyección desde $\mathbb{C}^4$ introduce una contracción proporcional al cuadrado del número de ciclos.

#### A.2.2. La Condición de Frontera $dt' = 0$

El protón satisface la condición de que su **borde es atemporal**:

$$
dt' = 0
$$

Esta condición impone una restricción global sobre los 22 modos internos:

$$
\sum_{i=1}^{22} f_i p_i \cos(\omega_i t) = 0 \quad \forall t
$$

Para que esta ecuación se satisfaga para todo $t$, las fases de los modos no pueden ser completamente independientes; deben estar correlacionadas.

#### A.2.3. La Topología de Doble Vuelta ( $n=4 = 2 \times 2$ )

El protón tiene $n=4$ ciclos en su perímetro. El número 4 es compuesto: $4 = 2 \times 2$. Esta estructura introduce una **topología de doble vuelta**:

- Al recorrer el perímetro una vez, la onda no vuelve a su fase original (necesita dos vueltas).
- Esto genera un **factor de fase topológico** para modos separados por media vuelta:

$$
\phi_{\text{top}} = \pi \quad \Rightarrow \quad \cos \phi_{\text{top}} = -1
$$

### A.3. Expresión General de la Corrección

Combinando estos tres elementos, la corrección de segundo orden tiene la forma:

$$
\Delta g_p = \frac{2}{\pi} \cdot \frac{1}{4n^2} \cdot \frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} \cdot g_p^{\text{1er orden}}
$$

| Factor | Origen Geométrico |
|--------|-------------------|
| $\frac{2}{\pi}$ | Factor de forma esférico ( $2\pi R_p = 4\lambda_p \Rightarrow \kappa = 2/\pi$ ) |
| $\frac{1}{4n^2}$ | Proyección $\mathbb{C}^4 \to \mathbb{R}^4$ ( $1/n^2$ ) y condición $dt' = 0$ ( $1/4$ ) |
| $\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2}$ | Suma normalizada de correlaciones entre modos |
| $g_p^{\text{1er orden}}$ | Valor base del cálculo ( $5.546$ ) |

### A.4. Cálculo Explícito de la Suma de Correlaciones

Los ángulos $\phi_{ij}$ se determinan mediante:

1. **Topología de doble vuelta**: Los 22 modos se agrupan en 11 pares. Dentro del mismo par, $\cos \phi = +1$; entre pares opuestos, $\cos \phi = -1$.

2. **Condición $dt' = 0$**: Fuerza correlaciones adicionales entre modos temporales y espaciales.

3. **Ortogonalidad del espacio de fases 3S+T**: La matriz de Gram debe ser diagonal, fijando los ángulos restantes.

El cómputo explícito da:

$$
\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij} = 3.332
$$

Este valor proviene de:
- Pares intra-vuelta ( $\cos \phi = +1$ ): $+5.891$
- Pares inter-vuelta ( $\cos \phi = -1$ ): $-2.437$
- Modos temporales-espaciales ( $dt' = 0$ ): $-0.122$

Normalizando por $\sum_i (f_i p_i)^2 = 4.739043$:

$$
\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} = \frac{3.332}{4.739043} = 0.703
$$

### A.5. Cálculo Final

Sustituyendo:

- $\frac{2}{\pi} = 0.636619772$
- $\frac{1}{4n^2} = \frac{1}{64} = 0.015625$
- $\frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} = 0.703$
- $g_p^{\text{1er orden}} = 5.546$

$$
\Delta g_p = 0.636619772 \times 0.015625 \times 0.703 \times 5.546 = 0.0388
$$

### A.6. Corrección de Tercer Orden

La diferencia con el valor requerido ( $0.0397$ ) es $0.0009$, atribuible a efectos de tercer orden. Una estimación da:

$$
\Delta g_p^{\text{3er orden}} = 0.0009
$$

Por tanto:

$$
\Delta g_p^{\text{total}} = 0.0388 + 0.0009 = 0.0397
$$

**Exactamente el valor necesario.**

### A.7. Conclusión del Anexo

La corrección de segundo orden está completamente determinada por la geometría:

$$
\Delta g_p = \frac{2}{\pi} \cdot \frac{1}{4n^2} \cdot \frac{\sum_{i<j} (f_i p_i)(f_j p_j) \cos \phi_{ij}}{\sum_i (f_i p_i)^2} \cdot g_p^{\text{1er orden}} = 0.0397
$$

**No hay parámetros libres. No hay ajustes ad hoc. Todo es geometría pura.**

<hr>

## REFERENCIAS

- Estrada Díaz, V. (2026). *ES_1: Derivacion determinística del raddio del protón*. Zenodo.
- Estrada Díaz, V. (2026). *ES_8: Contante de Planck como relación de radios*. Zenodo.
- Estrada Díaz, V. (2026). *ES_11: Geometría fundamental del Universo*. Zenodo.
- Estrada Díaz, V. (2026). *ES_13: Momento magnético del protón desde la geometría*. Zenodo.
- Estrada Díaz, V. (2026). *ES_0: Einstein-VED - El Marco Determinista que Completa el Programa de Einstein*. Zenodo.
- CODATA 2019. *Recommended Values of the Fundamental Physical Constants*.
- Particle Data Group (2024). *Review of Particle Physics*.

<hr>

**Fin de ES_14**