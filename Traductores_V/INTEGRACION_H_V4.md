# Integracion local de H en la base de V4

Fecha: 23 de octubre de 2026. Autor del proyecto: Victor Estrada Diaz.
Codigo: HL3, conforme a las condiciones del proyecto.

## Solucion recuperada

Se revisaron los tres directorios locales DEMUESTRA, UNIHOLOG y
V-COMPUTACION, incluidos nombres de archivo ignorados por las busquedas
ordinarias. No se consulto GitHub ni se publicaron archivos.

- `DEMUESTRA/Proyectos/ES_52/ES_52_Laminas_Q_V.md`, apartado 10:
  H por suma y diferencia de dos caminos, y construccion por acoplamiento.
- `UNIHOLOG/ES_52_Laminas_Q_V.md`: copia de esa construccion.
- `UNIHOLOG/ES_52_Maquina_V_UNIHOLOG.md`, apartados 12 a 12.2:
  interferencia y comparador determinista de lectura.
- `UNIHOLOG/Traductores_V/operaciones_senales.py`:
  `Bloque('h', ...).transformar_par` implementa la suma y diferencia.
- `UNIHOLOG/Traductores_V/circuito_senales_v.py`:
  ejecuta H, fase y recombinacion antes de la captura, conserva relaciones
  binarias terminales y las resuelve desde el disparo comun.
- `V-COMPUTACION/ES_52_09_ConceptosVcomputacion.md`: borrador que reserva
  la criptomaquina V4; no contiene el circuito de cifrado y descifrado.

No se encontro un ejecutable V4 ni Q4 anterior en los tres directorios.
Una busqueda adicional por nombres en SRC-VED tampoco encontro esos
ejecutables. Esto no demuestra que no existan en otras ubicaciones.

## Cambio realizado

`v4.py` conecta el controlador vigente `MaquinaVTemporal` con
`LatchV(CircuitoSenalesV(...))`. Reutiliza H, fase, propagacion y comparador
existentes, sin cambiar sus formulas ni sus archivos originales.
No incorpora simulacion Q, tablas globales de amplitudes ni sorteos.
Los pares de senales locales son los del componente ya existente.

La entrada y la secuencia de operaciones se declaran explicitamente:

```python
from v4 import V4

maquina = V4(1, [('h', 0), ('fase', 0, 0.0), ('h', 0)], inicial=(1,))
maquina.execute()             # prepara; no entrega una lectura
salida = maquina.capture_t0() # registra el disparo real y captura una vez
traza = maquina.auditoria_realizacion()
```

Este ejemplo verifica H-H sobre la entrada 1. No es un protocolo de cifrado.
V4 requiere las mismas fuentes declaradas y soporta los mismos acoplamientos
que el componente de senales instalado. La preparacion con entradas None
sigue pendiente de una realizacion de fuentes apropiada.

## Pruebas ejecutadas

Desde SRC-VED:

```text
python -B UNIHOLOG/Traductores_V/Pruebas_V/test_v4.py
```

Resultado: 10 pruebas correctas. El informe contiene 51 capturas auditadas
en ensayos de interferencia, recombinacion y propagacion, ademas de las
comprobaciones de fuentes y disparo real incluidas en las pruebas.

- H sin consulta de fuentes ni lectura publica antes de t0.
- H-H restaura las dos entradas binarias.
- H-fase-H coincide con las identidades analiticas de una unidad para
  cinco fases, dos entradas y cuatro instantes de ensayo: 40 casos.
- Conservacion de norma en esos casos, con tolerancia numerica de 1e-12.
- Propagacion por CNOT-CNOT-NOT desde una unica captura.
- Dos fuentes distintas consultadas en el mismo t0.
- Lectura repetida de la captura sin otra consulta de fuentes.
- Disparo con el reloj real y sin etiqueta temporal elegida por el usuario.
- Identidad simbolica H-H con variables sin valores asignados.
- Conservacion de los errores explicitos para acoplamientos conjuntos
  pendientes, entradas sin fuente y referencias indebidamente compartidas.

Los ensayos de reloj controlado verifican el contrato temporal del programa;
no son medidas de simultaneidad fisica ni de seguridad frente a inspeccion
del proceso. El codigo de prueba compara identidades analiticas despues de
la ejecucion; esos resultados no se introducen en V.

Se ejecutaron tambien, sobre copias locales para conservar los informes
anteriores, las regresiones existentes:

- `test_comparador_temporal.py`: 9 reglas, 5 rechazos de entradas invalidas,
  8 capturas de ensayo y 1 con reloj real; correcto.
- `test_relaciones_senales.py`: 10 identidades simbolicas y 3 regresiones
  numericas de H; correcto.

Evidencia:

- `Pruebas_V/resultados_integracion_h_v4.json`: resultados y SHA-256 de
  los ocho archivos de codigo involucrados.
- `Pruebas_V/integracion_h_v4/resultados_comparador_temporal.json`.
- `Pruebas_V/integracion_h_v4/resultados_relaciones_senales.json`.

## Trabajo pendiente delimitado

### Inversion de circuitos incorporada

`v4.invertir_circuito(unidades, operaciones)` valida y compila las conexiones,
invierte su orden y calcula cada operacion inversa. Admite H, NOT, XOR/CNOT,
SWAP, Toffoli, CZ, fase, Rx, Rz, CP y multiplicacion modular controlada.
Fourier inversa se expande en sus bloques antes de invertirlos. Las
operaciones destructivas como AND se rechazan porque no son reversibles.

Se ejecutaron siete pruebas adicionales mediante:

```text
python -B UNIHOLOG/Traductores_V/Pruebas_V/test_inversion_v4.py
```

Resultado: siete pruebas correctas y 54 casos de recuperacion exacta de la
entrada mediante circuito mas inversa antes de una unica captura. Los casos
incluyen senales locales, red binaria de tres unidades, fases controladas
sobre entradas de base y el dominio extendido modular N=15, M=2. La prueba
de Fourier verifica compilacion; no afirma ejecutado su acoplamiento.
El registro esta en `Pruebas_V/resultados_inversion_v4.json`.

Esta recuperacion no es descifrado de un mensaje clasico capturado: una
captura binaria no conserva en general los caminos y fases necesarios para
invertir una transformacion de senales. El protocolo de cifrado debe definir
la clave, el objeto transmitido y la operacion de recuperacion.

La integracion de H en esta base ejecutable esta comprobada para los casos
indicados. En la primera busqueda no se encontro el protocolo local de
cifrado/descifrado. Posteriormente, por indicacion del autor, se busco en la
literatura y se incorporo el circuito QOTP de Leung como instancia Q4/V4.
`qotp_v4.py` compila cifrado y descifrado por clave declarada. El banco
independiente `Pruebas_V/comparar_q4_v4_qotp.py` contrasta V con Qiskit.
El informe actualizado es [COMPARACION_Q4_V4_QOTP.md](./COMPARACION_Q4_V4_QOTP.md).
Se ensayaron 9.936 capturas comparativas y 1.656 recuperaciones correctas;
se registran por separado diferencias de umbral en fronteras numericas y
el acoplamiento Bell no implementado. No se demuestra equivalencia general
Q4/V4 ni fiabilidad fisica de dispositivos mediante esos resultados.

En particular, una CNOT entre caminos no factorizables seguida de H conserva
el diagnostico de conexion conjunta pendiente. La implementacion no oculta
ese limite con bits medidos anticipadamente ni con factores independientes.

Los cambios y nuevos informes estan en UNIHOLOG. Se conservaron DEMUESTRA,
V-COMPUTACION y los componentes originales sin modificaciones.
