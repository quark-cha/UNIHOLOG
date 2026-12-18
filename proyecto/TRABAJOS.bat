@echo off
cd C:\Users\vedq\Desktop\desarrollo\SRC-VED\UNIHOLOG
echo (1) Reunir toda la información de los MDs para generar los README e INDICE
echo ====================================================
echo Reunir informacion de todos los MDs para Zenodo
echo Todos los documentos tienen la forma ES_<n>_*.md o EN_<n>_*.md para la version inglesa
echo El orden de procesado es el orde numerico siendo n el numero de documento
echo es decir el documento ES_2_*.md se procesara antes que ES_11_*.md
echo esto se hace con:
python tools\resume.py
echo GENERA: README_ES.md y README_EN.md 
echo GENERA: INDICE_ES.md e INDICE_EN.md
echo ====================================================
echo (2) Generar los PDF de cada documento MD
echo ====================================================
echo AHORA Tenemos todos los .md necesarios
echo pero necesitamos convertir todos los mds a pdfs pero vamos a generarlos todos
echo independiente de los que vamos a pasar a Zenodo, es decir vamos a generarlos todos.
echo Esto se hace con:
python tools\md_to_pdf.py todos
echo GENERA: todos los pdfs en la carpeta tools\pdfs
echo GENERA: Otros formatos que podramos usar como los .docx y .odt
echo ====================================================
echo (3) Copiar los PDF y MD necesarios a la carpeta de la web y Zenodo
echo ====================================================
echo Ahora tenemos todos los pdfs necesarios para subir a Zenodo
echo esto se hace con:
.\ZENODO.bat
.\PDF.bat
echo GENERA: Todos los pdfs en la carpeta zenodo\pdfs
echo GENERA: Todos los md en la carpeta zenodo\md
echo GENERA: Un achivo UNIHOLOG.zip con todo lo necesario para subir a Zenodo
echo Los archivos que necesita Zenodo hay que hacerlo a mano, los .md no los necesitamos allí
echo GENERA: Todo lo necesario para la Web:
echo (a)de tools\pdfs a C:\Users\vedq\Desktop\#WEB\FTP\teorias\pdf\UNIHOLOG
echo (b) de .\*.md a C:\Users\vefdq\Desktop\#WEB\FTP\teorias\pdf\UNIHOLOG\md
echo para la web solo basta con FILEZILLA mover al servidor la raiz UNIHOLOG
echo ====================================================
echo Ahora tenemos todo listo para subir a Zenodo
echo y subir el archivo UNIHOLOG.zip 
echo rellenar los metadatos en Zenodo
echo ====================================================
echo (4) Ahora vamos a reunir en un unico ES_UNIHOLOG.md del trabajo en zenodo en español
echo y otro EN_UNIHOLOG.md del trabajo en zenodo en ingles
echo esto se hace con:
python tools\reune.py
echo GENERA: ES_UNIHOLOG.md y EN_UNIHOLOG.md con toda la información de los documentos
echo en cada idioma.