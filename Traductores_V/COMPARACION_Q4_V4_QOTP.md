# Prueba de cálculo, coste y fiabilidad de Q4/V4 — QOTP

Autor del proyecto: Víctor Estrada Díaz. Fecha: 23 de octubre de 2026.

## Resultado

Para las entradas independientes ensayadas, Q4 y V4 realizan las mismas
transformaciones de cifrado y descifrado dentro de la precisión numérica
indicada abajo. El número de puertas y de pares de señales crece linealmente.
No se ha demostrado equivalencia general de entradas entrelazadas ni se ha
medido la fiabilidad de dispositivos físicos.

## Qué se ejecutó

Se implementó el circuito QOTP descrito por Leung, sección 2.2 de
[Quantum Vernam Cipher](https://arxiv.org/pdf/quant-ph/0012077).
Para una clave clásica (a,b), el orden temporal es X, Z para cifrar y Z, X
para descifrar. V usa NOT y fase pi; la inversa usa fase -pi y NOT.

La clave se proporciona explícitamente y no se generan valores aleatorios.
La referencia Q es un circuito independiente con puertas X/Z nativas de
Qiskit 2.5.2. No se usa el compilador V para construir la referencia Q.
Todas las ejecuciones V de una unidad terminan antes de calcular la referencia
Q. El circuito V no recibe respuestas ni estados de Qiskit.

Se prepararon 69 estados: las seis direcciones de base Z, X e Y, y una malla
de 63 preparaciones Rx/Rz. Se recorrieron las cuatro claves, las etapas de
cifrado y recuperación, y los tres análisis de lectura Z/X/Y. Son 1.656
configuraciones diferentes, cada una capturada con seis referencias de
ensayo: 0, 0.125, 0.375, 0.5, 0.625 y 0.875. Total: 9.936 capturas.

La referencia de ensayo es una fuente explícita del comparador: no representa
una distribución ni un muestreo de resultados Q. La misma referencia se
consulta una sola vez en t0. Se verificó el bloqueo de lectura anterior y
la ausencia de consultas adicionales al repetir la lectura de la captura.

## Resultados de una unidad

| Control | Resultado |
| --- | --- |
| Error máximo entre componentes Q y V | 4.483e-16 |
| Error máximo entre pesos de lectura | 2.776e-16 |
| Error máximo de conservación de norma V | 4.441e-16 |
| Comparaciones de umbral fuera de fronteras numéricas | 9.298 |
| Diferencias fuera de esas fronteras | 0 |
| Casos en fronteras numéricas (distancia <= 1e-12) | 638 |
| Diferencias de umbral dentro de esas fronteras | 46 |
| Recuperaciones operacionales ensayadas | 1.656 |
| Errores en esas recuperaciones | 0 |

La comparación de componentes se hizo después de capturar, usando la traza
interna declarada por el circuito. Un bloque de análisis final fuerza a
procesar las fases antes de la captura; no se confunde una fase terminal
registrada sobre un bit con la evolución completa de ambos caminos.

Para comprobar recuperación se aplicaron preparación, cifrado, descifrado e
inversa de preparación, sin medida intermedia. El resultado esperado es el
bit inicial. Este control complementa la comparación de componentes, que
comprueba también el estado cifrado, no solo la cancelación final.

Las 46 diferencias aparecen al aplicar el mismo criterio de umbral a valores
que solo difieren por redondeo. No se ocultaron ni se modificó el umbral para
hacerlas desaparecer. Las 638 fronteras incluyen casos con lecturas iguales;
solo 46 discrepan. No son 46 errores de descifrado.

La lectura cuántica de una única ejecución no se identifica con el comparador
determinista V. Se contrastan las transformaciones y los pesos ideales, y se
muestra por separado lo que produce un mismo criterio numérico de umbral.

## Varias unidades y límites

Se ejecutaron registros producto de 2, 4 y 8 unidades y se contrastaron sus
pesos marginales con un circuito Q conjunto independiente. El error máximo
fue aproximadamente 3.0e-15. Estos controles no cubren entradas entrelazadas.

También se intentó preparar un par de Bell, cifrarlo y descifrarlo, y analizar
la primera unidad con H. Qiskit ejecuta el circuito. V4 detiene la preparación
con el diagnóstico de conexión conjunta CNOT pendiente. Por tanto, la versión
actual no computa todos los casos que admite Q4: el par de Bell es una prueba
concreta de ese límite, no una equivalencia supuesta.

## Coste observado

Se usó la clave (1,1) en todas las unidades: dos puertas para cifrar y otras
dos para descifrar por unidad. Se añadió Rx(0) como bloque de análisis por
unidad. La tabla cuenta las puertas QOTP separadas del análisis. El tiempo
incluye preparación, captura, comprobaciones temporales y auditoría V; es la
mediana de tres ejecuciones locales, no una medición de puertas físicas.

| Unidades | Puertas cifrado | Puertas descifrado | Pares V | Tiempo local V (ms) |
| --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 1 | 0.319 |
| 16 | 32 | 32 | 16 | 1.152 |
| 64 | 128 | 128 | 64 | 4.077 |
| 256 | 512 | 512 | 256 | 19.002 |
| 1024 | 2048 | 2048 | 1024 | 64.648 |

Q4 y V4 tienen el mismo orden lineal de puertas locales para QOTP. Se comprobó
el crecimiento del número de pares de V sin una tabla global de amplitudes.
Los tiempos de este equipo no establecen igualdad de velocidad o de
fiabilidad con un ordenador cuántico. No se incluyeron costes de distribución
de clave ni de transporte físico del mensaje.

## Uso y reproducción

El mensaje conserva sus señales en memoria entre cifrado y descifrado. No
se ha implementado un canal físico ni una serialización de señales. Medir
el mensaje cifrado y conservar solo ese bit no permite recuperar en general
el estado previo. La implementación prueba una composición coherente sin
lectura intermedia, seguida de una única captura.

```python
from qotp_v4 import circuito_qotp
from v4 import V4, invertir_circuito

preparacion = (('h', 0), ('fase', 0, 0.7))
clave = ((1, 1),)
operaciones = (
    preparacion
    + circuito_qotp(clave)
    + circuito_qotp(clave, descifrar=True)
    + invertir_circuito(1, preparacion)
    + (('rx', 0, 0.0),)
)
maquina = V4(1, operaciones, inicial=(0,))
maquina.execute()
salida = maquina.capture_t0()  # recupera (0,) tras deshacer preparación
```

Desde SRC-VED:

```text
python -B UNIHOLOG/Traductores_V/Pruebas_V/comparar_q4_v4_qotp.py
```

[Resultados completos y hashes](./Pruebas_V/resultados_q4_v4_qotp.json).
[Banco independiente de comparación](./Pruebas_V/comparar_q4_v4_qotp.py).
[Compilador QOTP para V4](./qotp_v4.py).

Conclusión del ensayo: mismo cálculo local dentro del error indicado y mismo
orden de puertas; recuperación correcta en los casos probados. No hay aún
igualdad general de capacidad ni una comparación de fiabilidad física.

Textos: CC BY-NC-SA 4.0. Código: HL3. Se aplican las condiciones éticas del
proyecto y del autor: https://estradad.es/licencia.php .
