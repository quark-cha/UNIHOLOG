@echo off
setlocal enabledelayedexpansion

REM ====================================================
REM Script para copiar archivos a la web (UNIHOLOG)
REM Ahora copia desde zenodo\ (preparado por zenodo.bat)
REM ====================================================

REM Cambia esta ruta a la raíz de tu web donde está la carpeta UNIHOLOG
set "WEB_ROOT=C:\Users\vedq\Desktop\#WEB\FTP\teorias\pdf"   

set "UNIHOLOG_DIR=%WEB_ROOT%\UNIHOLOG"
set "MD_DIR=%UNIHOLOG_DIR%\md"

set "ORIGEN_PDFS=zenodo"
set "ORIGEN_MDS=zenodo\md"

echo.
echo ====================================================
echo Copiando archivos a la web desde zenodo\
echo ====================================================
echo.

if not exist "%UNIHOLOG_DIR%" (
    echo ❌ Error: No existe el directorio %UNIHOLOG_DIR%
    pause
    exit /b 1
)

if not exist "%MD_DIR%" (
    echo 📁 Creando directorio %MD_DIR%
    mkdir "%MD_DIR%"
)

if not exist "%ORIGEN_PDFS%" (
    echo ❌ Error: No existe el directorio origen %ORIGEN_PDFS%
    echo    Ejecuta primero zenodo.bat
    pause
    exit /b 1
)

REM ====================================================
REM 1. Copiar README e índices (PDF) y todos los PDFs de zenodo\
REM ====================================================
echo.
echo Copiando PDFs desde %ORIGEN_PDFS%...

for %%f in ("%ORIGEN_PDFS%\*.pdf") do (
    copy "%%f" "%UNIHOLOG_DIR%\" >nul 2>nul
    echo   Copiado PDF: %%~nxf
)
rem copiar tambien pdf de UNIHOLOG completo
copy tools\pdfs\*_UNIHOLOG.pdf "%UNIHOLOG_DIR%\" >nul 2>nul

REM ====================================================
REM 2. Copiar MDs desde zenodo\md\
REM ====================================================
echo.
echo Copiando MDs para audiodescripción...

if exist "%ORIGEN_MDS%" (
    for %%f in ("%ORIGEN_MDS%\*.md") do (
        copy "%%f" "%MD_DIR%\" >nul 2>nul
        echo   Copiado MD: %%~nxf
    )
) else (
    echo ⚠ No existe el directorio %ORIGEN_MDS%
)

REM ====================================================
REM 3. Resumen
REM ====================================================
echo.
echo ====================================================
echo Copia completada
echo ====================================================
echo 📁 Origen PDFs: %ORIGEN_PDFS%
echo 📁 Destino PDFs: %UNIHOLOG_DIR%
echo 📁 Origen MDs: %ORIGEN_MDS%
echo 📁 Destino MDs: %MD_DIR%
echo ====================================================
pause