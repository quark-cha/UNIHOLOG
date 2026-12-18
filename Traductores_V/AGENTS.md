# Reglas de construccion de V declaradas por el autor

- V es una maquina convencional determinista. No introducir estadisticas,
  distribuciones de probabilidad, histogramas, estimadores ni muestreadores
  aleatorios para generar estados internos o salidas.
- El desconocimiento previo no autoriza a sustituir valores por sorteos.
  La preparacion conecta relaciones sin leer las entradas no fijadas.
- Un disparo exterior en t=t0 fija conjuntamente las entradas, incluidas
  las conectadas a etapas intermedias. Los modulos propagan esos valores
  conservando sus dependencias; no incorporan nuevos relojes ni medidas.
- Conocer una relacion no equivale a conocer sus valores de ejecucion.
- Los umbrales deterministas de lectura ya declarados no son estimadores
  estadisticos y no se calibran con resultados Q.
- Vf se verifica como precondicion independiente de la composicion V2.
  Recibe entradas Q_vbits conectadas, sin valores fijados previamente por
  su adaptador. Vf colapsa esas entradas dentro de colapsar(t0), usando
  el mismo disparo exterior. Conservar siempre el grafo de relaciones.
  No confundir el protocolo temporal probado con una equivalencia general
  de transformaciones que aun no se haya comprobado.
- Cualquier prediccion, estadistica o comparacion Q solicitada pertenece
  a programas externos, posteriores o independientes de la ejecucion V.
  Nunca retroalimentar esos resultados a la maquina ni exigirlos para
  ejecutar su circuito.
- No rechazar una conexion V solo porque tenga dependencias compartidas
  o no se haya probado su equivalencia con Q. Resolver las relaciones
  declaradas desde el disparo comun, registrar la traza y comparar despues.
  Identificar siempre el calculo efectivamente implementado, sin confundir
  propagacion binaria condicionada con una evolucion cuantica demostrada.
- No introducir V_ref, tablas globales de 2^n amplitudes, enumeracion de
  trayectorias ni simulacion Q dentro de V. No inventar nuevas premisas.
- Trabajar localmente en UNIHOLOG. No modificar DEMUESTRA, publicar,
  hacer commits ni modificar GitHub sin autorizacion expresa.

## Imagenes

- Guardar siempre las imagenes en ./img del proyecto o paquete; no junto
  a los ejecutables. En UNIHOLOG, usar su carpeta img compartida.
- Incluir los recursos img en los paquetes y referenciarlos por rutas locales.
