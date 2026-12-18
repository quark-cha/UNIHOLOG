import re
import os

def fix_markdown(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Corregir imágenes: !$$...$url$ -> ![texto](url)
    # Patrón: !$$(.*?)$$$(.*?)$$
    # El texto puede contener $ dentro (fórmulas), pero debemos capturar todo hasta el primer $$$ que es el separador antes de la URL
    # Realmente necesitamos una regex más robusta: buscar !$$, luego todo hasta $$, luego la URL que empieza por http o /
    pattern_img = r'!\$\$(.*?)\$\$\$(.*?)\$\$'
    # Pero en tu ejemplo: !$$Geometric ... $t = t_0 + 0$.$$$https://.../img.png$
    # Vemos que el texto alternativo tiene $ dentro, y el separador es $$$ (tres dólares)
    # Entonces: !$$(.*?)\$\$\$(.*?)\$\$
    def replace_img(match):
        alt_text = match.group(1).strip()
        url = match.group(2).strip()
        # Eliminar posibles $ sobrantes al inicio o final
        alt_text = alt_text.replace('$', '')  # o dejarlos si quieres, pero mejor quitarlos para que el texto sea legible
        # También podrías volver a poner \(...\) en lugar de $ para fórmulas dentro del alt text, pero no es necesario
        return f'![{alt_text}]({url})'
    
    content = re.sub(pattern_img, replace_img, content, flags=re.DOTALL)
    
    # 2. Corregir enlaces que hayan quedado con $ dentro: [texto con $](url) -> [texto](url) (quitar $)
    # Esto es más complejo, pero podemos buscar [texto] donde texto contenga $ y reemplazar $ por '' o por \(...\)
    # Por simplicidad, quitamos todos los $ dentro de los corchetes de los enlaces:
    # pattern_link = r'\[([^\]]*)\]\s*\(([^)]*)\)'
    # y dentro del grupo1 reemplazar $ por '' o por \(...\)
    def fix_link(match):
        text = match.group(1)
        url = match.group(2)
        # Quitar $ del texto (o reemplazar por \(...\) si eran fórmulas, pero es mejor dejarlo plano)
        clean_text = text.replace('$', '')
        return f'[{clean_text}]({url})'
    
    content = re.sub(r'\[([^\]]*)\]\s*\(([^)]*)\)', fix_link, content)
    
    # 3. Revertir las sustituciones de fórmulas que no deberían haber cambiado:
    # Si originalmente tenías \(...\) y ahora tienes $...$, y quieres recuperar \(...\), haz lo contrario:
    # content = content.replace('$', '')? No, porque quieres mantener las fórmulas como $...$ si prefieres ese estilo.
    # Pero para no romper más, si tenías \(...\) y lo convertiste a $...$, puedes dejarlo así, pero asegúrate de que no haya $ sueltos.
    # Como no sabemos tu preferencia, te sugiero dejar las fórmulas con $...$ (que es estándar en Markdown para inline math en muchos editores).
    # Pero si tenías ecuaciones en bloque con \[...\], ahora están con $$...$$, que es correcto para bloque.
    # El problema fue solo en imágenes y enlaces, así que lo corregimos arriba.
    
    # 4. Guardar el archivo corregido
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Corregido: {filepath}")

# Ejecutar para todos los archivos .md en un directorio
directorio = '.'  # Cambia por la ruta donde están tus archivos
for root, dirs, files in os.walk(directorio):
    for file in files:
        if file.endswith('.md'):
            fix_markdown(os.path.join(root, file))