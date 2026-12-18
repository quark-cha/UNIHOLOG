# Traducciones de ES_52 en UNIHOLOG

Fecha: 16 de octubre de 2026.

Se añadieron seis traducciones inglesas y seis francesas en UNIHOLOG, sin
modificar DEMUESTRA ni los documentos originales españoles. Se conservaron
autoría, fórmulas, identificadores, dependencias, código, licencia y alcance
de las afirmaciones. No se añadieron máquinas ni premisas a V, ni se
generaron certificaciones de las traducciones.

## Documentos

| Documento | Inglés | Francés |
| --- | --- | --- |
| Principal | [EN_52](../EN_52_Maquina_V_UNIHOLOG.pdf) | [FR_52](../FR_52_Maquina_V_UNIHOLOG.pdf) |
| Láminas | [EN_52](../EN_52_Laminas_Q_V.pdf) | [FR_52](../FR_52_Laminas_Q_V.pdf) |
| Traductores y compiladores | [EN_52](../EN_52_Traductores_y_compiladores_de_V.pdf) | [FR_52](../FR_52_Traductores_y_compiladores_de_V.pdf) |
| Presentación | [EN_52](../EN_52_Presentacion_comunidad.pdf) | [FR_52](../FR_52_Presentacion_comunidad.pdf) |
| Índice de recursos | [EN_52](../EN_52_Indice_recursos.pdf) | [FR_52](../FR_52_Indice_recursos.pdf) |
| Relaciones, medida y Bell | [EN_52](../EN_52_Relaciones_medida_y_Bell.pdf) | [FR_52](../FR_52_Relaciones_medida_y_Bell.pdf) |

Cada traducción tiene Markdown, HTML y PDF. Los doce documentos traducidos
se sitúan en la raíz de UNIHOLOG para respetar la exploración y publicación
existentes, que utilizan nombres planos. El original español de traductores
continúa en su subcarpeta y no se modifica.

Los PDF y HTML publicables están copiados y verificados en `pdfs/`; los HTML
también están en `htmls/`. Los enlaces entre los documentos traducidos son
relativos en Markdown y HTML, con prefijo EN_52 o FR_52 según el idioma.
En los PDF se resuelven contra la dirección publicada de UNIHOLOG para
conservar su carácter pulsable. No apuntan a traducciones inexistentes en
DEMUESTRA. Los programas, imágenes, informes originales y citas externas
conservan sus destinos reales y no se renombran como si se hubieran traducido.

Las imágenes de las láminas son las originales, incluido el texto que pueda
estar dentro de ellas. Se tradujeron las explicaciones y los pies de figura;
no se redibujaron ni se alteraron las imágenes ni las fórmulas originales.

## Comprobaciones

- Doce traducciones completas con las mismas secciones, fórmulas, bloques de
  código, imágenes y directivas Deps que sus fuentes.
- 232 expresiones matemáticas conservadas en cada traducción del principal.
- 34 enlaces documentales comprobados en cada idioma y veinte enlaces PDF
  recíprocos comprobados mediante las anotaciones de los doce PDF.
- Portadas renderizadas y revisadas, junto con las primeras páginas de
  los documentos principales inglés y francés.
- Veinticuatro copias publicables de HTML/PDF idénticas a los originales
  traducidos. Dieciocho originales españoles MD/HTML/PDF sin cambios.
- Cien archivos controlados de DEMUESTRA sin cambios.
- Seis tests locales superados, incluido que la ficha del proyecto 52 abra
  el principal del idioma, no el anexo que quede último alfabéticamente.

Informes: `traducciones_ES_52.json` y
`documentacion/ES52_EN_FR_verificacion_pdf.json`.

## Ajustes de publicación exclusivamente en UNIHOLOG

El catálogo de UNIHOLOG añade los títulos inglés y francés del principal
sin modificar el español. `web-base/documentos_principales.csv` selecciona
el PDF principal para cada idioma del proyecto 52. Su lector se incorpora
a la plantilla PHP y se conservan las reglas de selección existentes para
los demás proyectos. La publicación admite HTML además de los formatos
anteriores, para que los enlaces HTML del índice traducido tengan destino.

Los gestores sustituidos están respaldados en
`bck/traducciones_ES_52_20261016/`.

No se ejecutó publica.py, no se publicó en la web ni en Zenodo y no se
ejecutó Git ni se modificó GitHub. Los enlaces web de las traducciones
estarán disponibles después de la publicación de UNIHOLOG por el autor.

## Repetir la verificación y la generación

Desde UNIHOLOG:

```text
python es52_idiomas.py
python es52_idiomas.py --render
python -m unittest discover -s tests -p test_es52_idiomas.py
```

El primer comando valida las traducciones; el segundo regenera los doce
HTML/PDF y sus copias locales. Ninguno publica ni modifica DEMUESTRA. Las
traducciones no se actualizan automáticamente cambiando palabras: si se
modifica el contenido español, hay que revisar las traducciones antes de
regenerarlas. La validación detecta cambios de fórmulas o de estructura.
