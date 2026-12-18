# ES_31: Sobre el signo del redshift cosmológico
## Una predicción falsable de energía oscura cero

**Autor:** Víctor Estrada Díaz  
**Web:** [estradad.es](https://estradad.es) | **ORCID:** 0000-0001-9942-1021  
**Obra base:** [Zenodo](https://zenodo.org/records/18816405) · [Mis teorías](https://estradad.es/catalogo.php) · [Einstein-VED](https://estradad.es/catalogo.php#einstein-ved)  
**Licencia:** CC BY-NC-SA 4.0 

<hr>

## Resumen

El modelo cosmológico estándar ( $\Lambda$CDM) interpreta el corrimiento al rojo cosmológico como evidencia de expansión espacial. Este artículo demuestra que tal interpretación invierte la flecha del tiempo en la definición de expansión. En la física clásica y relativista, la expansión requiere $dr/dt > 0$ con $dt > 0$ (distancias aumentando hacia el futuro). La cosmología observa corrimiento al rojo desde el pasado ( $dt < 0$ ) y lo etiqueta como expansión. Este error de signo fuerza la introducción de una constante cosmológica positiva $\Lambda$ para compensar. Una predicción directa e independiente del modelo se sigue: si $\Lambda$CDM es correcto, la deriva del corrimiento al rojo $dz/dt_0$ debería ser positiva para galaxias distantes; si la interpretación correcta es que el corrimiento al rojo mide profundidad temporal, entonces $dz/dt_0 < 0$. El test de Sandage-Loeb, ya en curso con ESPRESSO, ELT-ANDES y SKA1-mid, discriminará entre ambos signos dentro de una década. Además, una derivación algebraica previa (Einstein-VED) muestra que $\Lambda = 0$ emerge de primeros principios cuando $G$ se deriva geométricamente, sin dejar ningún grado de libertad residual. $\Lambda$CDM no corrige la dinámica — corrige un error de signo en la definición de expansión.

<hr>

## 1. La definición física de expansión

En la física clásica y en la relatividad especial y general, el término *expansión* aplicado a una distancia $r(t)$ entre dos objetos significa:

$$
\frac{dr}{dt} > 0 \quad \text{con} \quad dt > 0
$$

La condición $dt > 0$ no es trivial. Establece que la expansión es una propiedad **dirigida hacia el futuro**. Cuando decimos "el universo se expande", queremos decir que si esperamos una cantidad positiva de tiempo hacia el futuro, las distancias serán mayores.

Esto no es una convención. Se sigue de la estructura causal del espacio-tiempo: el futuro es físicamente distinguible del pasado. No hay simetría que nos permita invertir $dt$ sin cambiar el significado de la palabra "expansión".

<hr>

## 2. Lo que la cosmología estándar observa realmente

Los sondeos cosmológicos (JWST, SDSS, DESI) observan:

- Galaxias distantes con corrimiento al rojo $z > 0$
- La luz fue emitida en el tiempo cósmico $t_{\text{em}} = t_0 - \Delta t$, con $\Delta t > 0$
- Por tanto: $dt = t_{\text{em}} - t_0 = -\Delta t < 0$

La interpretación estándar es:

$$
z = \frac{\lambda_{\text{obs}} - \lambda_{\text{em}}}{\lambda_{\text{em}}} \approx \frac{v}{c} \quad \text{(para $z$ pequeño)}
$$

donde $v = dr/dt$ es una velocidad de recesión.

Pero **la $v$ observada se deriva de luz emitida en el pasado**. La cantidad realmente medida es:

$$
\left. \frac{dr}{dt} \right|_{dt < 0}
$$

La cosmología estándar entonces escribe:

$$
\frac{dr}{dt} > 0 \quad \text{con} \quad dt < 0
$$

y llama a esto "expansión".

<hr>

## 3. La inversión de signo

Hagamos explícita la inversión:

| Concepto | Física clásica/relativista | Cosmología estándar |
|----------|---------------------------|---------------------|
| Dirección temporal | $dt > 0$ (futuro) | $dt < 0$ (pasado) |
| Cantidad medida | $dr/dt$ (predicción futura) | $dr/dt$ (observación pasada) |
| Signo de expansión | $dr/dt > 0,\ dt > 0$ | $dr/dt > 0,\ dt < 0$ |
| Estatus | Definición | **Error de signo** |

Esto no es una cuestión de interpretación. Si aplicamos la misma convención de signo consistentemente, lo que la cosmología llama "expansión" es en realidad:

$$
\left. \frac{dr}{dt} \right|_{dt < 0} = - \left. \frac{dr}{d(-t)} \right|_{d(-t) > 0}
$$

Es decir, es la **inversión temporal** de una contracción dirigida hacia el futuro.

<hr>

## 4. Por qué $\Lambda$ parece necesaria (y por qué es un artefacto)

Las ecuaciones de Friedmann con una constante cosmológica son:

$$
\left(\frac{\dot{a}}{a}\right)^2 = \frac{8\pi G}{3}\rho + \frac{\Lambda}{3}
$$

Si uno asume erróneamente que un $dr/dt > 0$ dirigido hacia el pasado implica una aceleración dirigida hacia el futuro, entonces:

- Las observaciones de supernovas de alto $z$ (Perlmutter, Riess, 1998) muestran magnitudes más débiles de lo esperado
- Esto se interpreta como "la expansión se está acelerando"
- Se introduce $\Lambda > 0$ para ajustar el signo

Pero si la interpretación correcta es que $z$ mide **profundidad temporal** (no distancia espacial), entonces:

- No se necesita aceleración
- $\Lambda = 0$ es el valor natural
- El aparente oscurecimiento se explica por una relación $r(t)$ diferente sin $\Lambda$

Por tanto: **$\Lambda$ no corrige la dinámica. $\Lambda$ corrige el error de signo en la definición de expansión.**

<hr>

## 5. La predicción falsable: deriva del corrimiento al rojo

El test de Sandage-Loeb (Sandage 1962, Loeb 1998) mide la derivada temporal del corrimiento al rojo cosmológico:

$$
\dot{z} \equiv \frac{dz}{dt_0}
$$

donde $t_0$ es el tiempo del observador.

### 5.1 Predicción de $\Lambda$CDM

En $\Lambda$CDM con $\Lambda > 0$ y expansión acelerada:

- $\dot{z} > 0$ para $z \lesssim 2$
- $\dot{z} = 0$ en $z \approx 2$
- $\dot{z} < 0$ para $z \gtrsim 2$ (pero pequeño en magnitud)

Para $z$ muy altos (ej., $z \sim 14$, observados por JWST), $\Lambda$CDM predice:

$$
\dot{z}_{\Lambda\text{CDM}} \sim +10^{-9} \ \text{año}^{-1} \quad \text{(positivo, pequeño)}
$$

### 5.2 Predicción de este marco

Si el corrimiento al rojo mide **profundidad temporal** — es decir, la diferencia en tiempo propio entre observador y emisor — entonces:

$$
z \propto \Delta t_{\text{lookback}}
$$

A medida que el tiempo del observador $t_0$ aumenta, el tiempo de retroceso a una galaxia dada **disminuye** porque el universo envejece. Por tanto:

$$
\frac{dz}{dt_0} < 0 \quad \text{para todo } z
$$

No hay cambio de signo. No hay cruce por cero. Estrictamente negativo.

<hr>

## 6. El experimento que decide

El test ya está en curso:

| Instrumento | Inicio | Objetivo | Sensibilidad |
|-------------|-------|----------|--------------|
| ESPRESSO (VLT) | 2018 | Bosque Lyman-$\alpha$ | $\dot{z} \sim 10^{-9}$ |
| ANDES (ELT) | ~2030 | Galaxias de alto $z$ | $\dot{z} \sim 10^{-10}$ |
| SKA1-mid | ~2027 | Línea de 21 cm | $\dot{z}$ en $z \sim 1$–$3$ |

**Crucialmente:** el test de Sandage-Loeb es **independiente del modelo**. No asume una escalera de distancias. No asume una constante de Hubble. Mide $\dot{z}$ directamente usando líneas atómicas (hidrógeno, Lyman-$\alpha$, 21 cm) — patrones de frecuencia absolutos.

Sin circularidad. Sin cadena de calibración. Solo: medir $\lambda(t_0)$ y $\lambda(t_0 + \Delta t)$.

<hr>

## 7. Los dos resultados posibles

| Resultado | $\Lambda$CDM | Este marco |
|-----------|------|------------|
| $\dot{z} > 0$ a alto $z$ | Soportado | Falsificado |
| $\dot{z} < 0$ a alto $z$ | Falsificado | Soportado |
| $\Lambda$ | $> 0$ requerida | $= 0$ algebraicamente |

Antes de 2030, los datos de ELT-ANDES o SKA1-mid decidirán.

<hr>

## 8. Derivación algebraica de que $\Lambda = 0$ (Einstein-VED)

En la obra base **Einstein-VED** (Zenodo: [18816405](https://zenodo.org/records/18816405)) se demuestra que:

- La materia es energía de onda confinada
- La estabilidad requiere un número entero $n$ en la ecuación de onda
- La configuración estable mínima es $n = 2$
- A partir de $n = 2$, la constante gravitatoria $G$ emerge **geométricamente**, sin parámetros libres

Las ecuaciones de Einstein son:

$$
G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}
$$

Si $G$ está completamente determinada por la geometría (sin parámetro libre), entonces el lado izquierdo está **completamente restringido**. No queda ningún grado de libertad residual para absorber un $\Lambda$ no nulo.

Por tanto:

$$
\Lambda = 0 \quad \text{algebraicamente}
$$

Esto no es una conjetura. Es una consecuencia de derivar $G$ a partir de primeros principios, como se muestra en los documentos completos disponibles en [estradad.es/catalogo.php](https://estradad.es/catalogo.php).

<hr>

## 9. Conclusión

$\Lambda$CDM descansa sobre un error de signo: interpretar un $dr/dt > 0$ dirigido hacia el pasado como expansión dirigida hacia el futuro. Este error fuerza la introducción de una constante cosmológica positiva.

Dos pruebas independientes convergen:

1. **Observacional:** La deriva del corrimiento al rojo de Sandage-Loeb mostrará $\dot{z} < 0$ para todo $z$, falsificando la expansión acelerada y apoyando $\Lambda = 0$.
2. **Algebraica:** Derivar $G$ a partir de la geometría (Einstein-VED) no deja espacio para $\Lambda$; $\Lambda = 0$ emerge necesariamente.

$\Lambda$ no corrige la dinámica del universo. $\Lambda$ corrige un error de signo en la definición de expansión.

<hr>

## Referencias

1. Sandage, A. (1962). *ApJ*, 136, 319.  
2. Loeb, A. (1998). *ApJ*, 499, L111.  
3. Liske, J. et al. (2008). *MNRAS*, 386, 1192.  
4. ESPRESSO Collaboration (2021). *A&A*, 645, A112.  
5. ANDES/ELT Science Case (2023). *arXiv:2311.03275*.  
6. SKA Cosmology Science (2020). *arXiv:2003.12797*.  
7. Estrada Díaz, V. (2026). *The theory that will reconcile Quantum Mechanics with Einstein's Relativity*. Zenodo. [https://doi.org/10.5281/zenodo.18816405](https://doi.org/10.5281/zenodo.18816405)  
8. Estrada Díaz, V. Sitio web personal: [https://estradad.es](https://estradad.es) — [Mis teorías](https://estradad.es/catalogo.php), [UNIHOLOG](https://estradad.es/catalogo.php#uniholog), [Einstein-VED](https://estradad.es/catalogo.php#einstein-ved)

<hr>

**Fin de ES_31**