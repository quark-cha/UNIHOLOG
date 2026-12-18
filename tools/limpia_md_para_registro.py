import re

# Lee el archivo original (pégalo en un archivo llamado 'original.md' o ajusta la ruta)
with open('original.md', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Eliminar líneas que contienen URLs de imágenes de estradad.es/teorias/img/
#    (esto incluye las descripciones para ciegos que vienen después, porque están en líneas separadas)
lines = content.split('\n')
cleaned_lines = []
skip_next = False
for line in lines:
    # Si la línea tiene una URL de imagen decorativa, saltar esta línea
    if re.search(r'!$$.*?$$$https://estradad\.es/teorias/img/.*?$', line):
        skip_next = True  # También saltar la siguiente línea (descripción para ciegos)
        continue
    if skip_next:
        # Si la línea actual es una descripción para ciegos o está vacía, saltar
        if re.search(r'(Descripción|Description).*?:', line) or line.strip() == '':
            skip_next = False
            continue
        else:
            skip_next = False
    # Conservar líneas con figuras matemáticas (que son texto, no URLs de imágenes)
    cleaned_lines.append(line)

content = '\n'.join(cleaned_lines)

# 2. Eliminar las imágenes de Wikipedia (octete y decuplete)
content = re.sub(r'!$$.*?$$$https://upload\.wikimedia\.org/.*?$\n', '', content)

# 3. Eliminar etiquetas HTML de imágenes y GIFs adicionales
content = re.sub(r'<img.*?>', '', content)
content = re.sub(r'!$$.*?$$$.*?\.gif.*?$', '', content)

# 4. Añadir encabezado del Registro (si no está ya)
if not content.startswith('# ESCRITO DE SOLICITUD'):
    header = '''# ESCRITO DE SOLICITUD DE INSCRIPCIÓN EN EL REGISTRO TERRITORIAL DE LA PROPIEDAD INTELECTUAL

**Nº de Expediente:** ____________________  
*(A rellenar según la notificación del Registro)*

**OBRA QUE SE PRESENTA:**  
**Título:** Einstein-VED: El Marco Determinista que Completa el Programa de Einstein  
**Autor:** Víctor Estrada Díaz  
**ORCID:** 0000-0001-9942-1021  
**Número de Volúmenes:** 1 (uno)

**DECLARACIÓN DEL AUTOR:**  
Declaro bajo mi responsabilidad que el presente texto, las fórmulas matemáticas, las figuras geométricas, los gráficos de análisis (Gaia) y el código fuente referenciado han sido creados exclusivamente por mí o por terceros cuyos derechos tengo debidamente cedidos, **no utilizando herramientas de inteligencia artificial generativa para la generación directa de dichos contenidos protegibles**. Las imágenes eliminadas en esta versión para registro eran meramente ilustrativas y generadas por IA, sin valor científico. El contenido sustancial es original.

**REPOSITORIOS DE CÓDIGO ABIERTO (CC BY-SA):**  
- GitHub usuario **quark-cha**  
  - UNIHOLOG (Tomo II)  
  - Einstein-VED (Tomo I)  
  - materia_oscura (análisis de datos Gaia)

**ADVERTENCIA DEL REGISTRO (aceptada por el autor):**  
Se hace constar que los juegos, sistemas, proyectos, ideas, técnicas, conceptos, metodologías, procedimientos para hacer o construir cosas, métodos o descubrimientos científicos o técnicos, principios matemáticos, fórmulas y algoritmos, o cualquier concepto, proceso o método de trabajo, así como inventos, diseños industriales, nombres comerciales, marcas y/o logotipos, no quedan protegidos en sí mismos por la legislación de Propiedad Intelectual. La presente inscripción cubre única y exclusivamente los derechos de propiedad intelectual sobre el texto, las fórmulas y las figuras originales tal y como figuran en el ejemplar identificativo de la creación aportado a este Registro.

<hr>
'''
    content = header + content

# 5. Añadir pie de página con sección para número de páginas
footer = '''

<hr>

**[SECCIÓN EN BLANCO PARA NÚMERO DE PÁGINAS]**  
*En este espacio, una vez convertido el documento a .docx, deberá indicarse manualmente el número total de páginas que comprende este ejemplar, conforme a lo requerido por el Registro.*  
**Número total de páginas de este volumen:** ________  

<hr>

**Nota final:** El autor declara que el presente documento no contiene ilustraciones, códigos fuente incrustados u otros elementos generados mediante inteligencia artificial. Todo el contenido sustancial (texto, fórmulas, figuras geométricas originales, gráficos de análisis) es fruto de su trabajo intelectual original. Los programas informáticos que implementan las fórmulas de este marco están disponibles en repositorios públicos bajo licencia CC BY-SA.

**Autor:** Víctor Estrada Díaz  
**ORCID:** 0000-0001-9942-1021  
**DOI:** 10.5281/zenodo.17172925  
**Web:** https://estradad.es  
**Licencia del texto y figuras:** CC BY-SA 4.0  
**Código fuente:** https://github.com/quark-cha (repositorios UNIHOLOG, Einstein-VED, materia_oscura)
'''

content = content + footer

# Guardar el archivo limpio
with open('registro_einstein_ved_limpio.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Archivo limpiado guardado como 'registro_einstein_ved_limpio.md'")
print("📌 Revisa manualmente que no queden líneas sueltas de descripciones de imágenes.")