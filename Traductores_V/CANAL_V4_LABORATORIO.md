# Ensayo de comunicacion entre dos extremos V4

Autor: **Victor Estrada Diaz**. Codigo HL3 y textos CC BY-NC-SA 4.0,
con las condiciones del autor: https://estradad.es/licencia.php.

El programa `Pruebas_V/ensayo_canal_v4.py` arranca dos procesos independientes
en el mismo ordenador y transmite exclusivamente por TCP en `127.0.0.1`.
El extremo receptor devuelve el resumen SHA-256 del mensaje dentro de una
respuesta cifrada y autenticada con una clave independiente para ese sentido.
Todos los mensajes son ficticios. No hay servicios externos ni simulador Q.

Cada bloque de hasta 32 bytes se prepara en una V4 real del proyecto, con
operaciones NOT declaradas por los bits de la clave. La salida procede de
`execute()` y de una sola `capture_t0()` por preparacion. Un mensaje grande
contiene varias preparaciones, no una unica captura global del mensaje.
El mensaje vacio no necesita un circuito y queda autenticado igualmente.

Fuera de V4 se generan dos claves de un solo uso mediante la fuente
criptografica del sistema. Cada reserva consume 32 bytes para HMAC-SHA256 y
tantos bytes independientes como tiene el mensaje para el cifrado. La reserva
se quema incluso si falla el envio. El receptor autentica antes de descifrar y
rechaza intervalos repetidos o solapados bajo un cierre de exclusion mutua.

Ejecutar desde la raiz del proyecto:

```powershell
python -B UNIHOLOG/Traductores_V/Pruebas_V/ensayo_canal_v4.py --mensajes 1000 --trabajadores 8 --exhaustivo
python -B -m unittest discover -s UNIHOLOG/Traductores_V/Pruebas_V -p test_canal_v4.py
```

La primera orden escribe `Pruebas_V/resultado_canal_v4_local.json` solo si
terminan todas las comprobaciones. Incluye prueba binaria, UTF-8, vacia y de
2048 bytes; alteracion de cada byte de una trama; truncado, datos sobrantes,
clave ajena, direccion equivocada, repeticion, solapamiento autenticado,
entrega fuera de orden, limites, agotamiento y reservas simultaneas. El modo
exhaustivo contrasta los 65.536 pares posibles de byte y clave con XOR,
como referencia externa posterior a la ejecucion de V4.

Las pruebas de estado adicionales fuerzan fallos tras reservar y tras
autenticar, repeticion concurrente y todos los prefijos truncados de una trama.

## Alcance

Es un banco de ensayo, **no un canal preparado para datos reales**. El estado
vive en memoria y las claves se renuevan en cada ejecucion; no se exportan.
Una caida pierde mensajes pendientes. Python no garantiza borrar copias de
claves en memoria. La autenticacion acredita posesion de la clave compartida,
no la identidad personal ni el no repudio. Cabeceras y tamanos son visibles.

Superar los ensayos no demuestra seguridad criptografica de la maquina V,
resistencia general a ataques, denegacion de servicio o equipos comprometidos.
El ensayo no implementa la persistencia, recuperacion ni aprovisionamiento
entre ordenadores del documento previo V4-OTP-FILES/1; no modifica ese trabajo.

## Canal interactivo y pruebas de phishing

Abrir `Abrir_canal_V4.pyw` con Python o ejecutar:

```powershell
python -B UNIHOLOG/Traductores_V/canal_v4_interactivo.py
```

La ventana muestra dos extremos, A y B, cada uno en su propio proceso, con
envios en ambos sentidos por TCP local y acuses cifrados y autenticados.
Escribe en el cuadro inferior de un extremo y pulsa su boton de enviar.
Los ejemplos permiten comprobar mensajes normales, enlaces enganosos,
peticiones de secretos, suplantacion sin la clave y alteracion de una trama.
Los procesos se cierran al cerrar la ventana. No se guarda el historial.
Al dejar el raton sobre un boton aparece encima una explicacion de su
funcion; tambien se muestra al recorrer los botones con Tab. Arriba a la
derecha, el boton «Ficha de la maquina», con icono, abre el esquema de los
dos extremos y una ficha sobre funcionamiento, proteccion y limites.
Cada sentido dispone de 4 MiB de clave efimera; al agotarse hay que cerrar
y abrir otra sesion. El limite de texto es 1000 bytes UTF-8 y se aplica
ademas el limite de 2048 bytes al mensaje JSON codificado.

El receptor verifica la clave antes de interpretar el texto. Despues,
`filtro_phishing_v4.py` aplica reglas locales fuera de V4. Advierte de
destinos ajenos al dominio esperado `banco.test`, etiquetas con un destino
distinto del visible, uso de @ en la direccion, dominios internacionales,
direcciones IP, HTTP, texto bidireccional y menciones de secretos o urgencia.
La lista de dominios la establece el receptor, nunca el propio mensaje.
Todas las direcciones de los ejemplos son ficticias. No se abren enlaces,
no se consulta su reputacion ni se contacta con ellos.

Un mensaje autenticado puede contener phishing: tener la clave no vuelve
inocuo su contenido. Los avisos no son una clasificacion universal. La regla
de secretos, por ejemplo, tambien avisa ante «No compartas tu contrasena»;
un engano que no coincida con las reglas puede pasar sin aviso. No se afirma
una tasa de deteccion en mensajes reales a partir de estos ejemplos.

Validacion adicional:

```powershell
python -B -m unittest discover -s UNIHOLOG/Traductores_V/Pruebas_V -p test_phishing_v4.py
python -B UNIHOLOG/Traductores_V/Pruebas_V/probar_canal_interactivo.py
```

El informe `Pruebas_V/resultado_canal_interactivo.json` recoge 26 casos:
22 con advertencias esperadas y 4 controles sin indicios. Cada mensaje viaja
cifrado por el canal antes del analisis. Tambien se comprueban cuatro ataques
al transporte y 100 mensajes adicionales en ambos sentidos.

El avance comprobado es de integracion y funcionamiento: una interfaz
utilizable, comunicacion autenticada y explicaciones de las alertas. No se
deduce una ventaja criptografica exclusiva de V4: HMAC y las reglas de
phishing son componentes externos; tampoco es una prueba entre equipos
fisicos distintos ni un sistema listo para desplegar en Internet.
