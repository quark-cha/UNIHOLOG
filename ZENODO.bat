@echo off
setlocal enabledelayedexpansion

REM ====================================================
REM Script para preparar archivos PDF y MD para Zenodo
REM ====================================================

set "ZENODO_DIR=zenodo"
set "ZIP_DIR=%ZENODO_DIR%\zip"
set "UNIHOLOG_ZIP=%ZIP_DIR%\UNIHOLOG.zip"
set "PDFS_DIR=tools\pdfs"

echo.
echo ====================================================
echo Preparando PDFs y MDs para Zenodo
echo ====================================================
echo.

REM ====================================================
REM 1. Crear directorios
REM ====================================================
if exist "%ZENODO_DIR%" rmdir /s /q "%ZENODO_DIR%" 2>nul
mkdir "%ZENODO_DIR%" 2>nul
mkdir "%ZENODO_DIR%\md" 2>nul
mkdir "%ZIP_DIR%" 2>nul

REM ====================================================
REM 2. Copiar README e índices (PDFs)
REM ====================================================
echo Copiando README e indices (PDF)...

for %%f in (README_ES.pdf README_EN.pdf INDICE_ES.pdf INDEX_EN.pdf) do (
    if exist "%PDFS_DIR%\%%f" (
        copy "%PDFS_DIR%\%%f" "%ZENODO_DIR%\" >nul 2>nul
        echo   Copiado PDF: %%f
    )
)

REM ====================================================
REM 3. Copiar ES_*.pdf y EN_*.pdf (solo los que cumplen patrón)
REM ====================================================
echo.
echo Copiando documentos ES_* (PDF)...

powershell -command "Get-ChildItem '%PDFS_DIR%\ES_*.pdf' | Where-Object { $_.Name -match '^ES_\d+_.*\.pdf$' } | ForEach-Object { Copy-Item $_.FullName '%ZENODO_DIR%' -Force; Write-Host '  Copiado PDF:' $_.Name }"

echo.
echo Copiando documentos EN_* (PDF)...

powershell -command "Get-ChildItem '%PDFS_DIR%\EN_*.pdf' | Where-Object { $_.Name -match '^EN_\d+_.*\.pdf$' } | ForEach-Object { Copy-Item $_.FullName '%ZENODO_DIR%' -Force; Write-Host '  Copiado PDF:' $_.Name }"

REM ====================================================
REM 4. Copiar los MDs correspondientes (buscando en el directorio padre)
REM ====================================================
echo.
echo Copiando archivos MD...

for %%f in ("%ZENODO_DIR%\*.pdf") do (
    set "pdfname=%%~nf"
    set "mdname=!pdfname!.md"
    if exist "!mdname!" (
        copy "!mdname!" "%ZENODO_DIR%\md\" >nul 2>nul
        echo   Copiado MD: !mdname!
    ) else (
        echo   MD no encontrado: ..\!mdname!
    )
)

REM ====================================================
REM 5. Contar archivos
REM ====================================================
for /f %%a in ('dir /b "%ZENODO_DIR%\*.pdf" 2^>nul ^| find /c /v ""') do set COUNT_PDF=%%a
for /f %%a in ('dir /b "%ZENODO_DIR%\md\*.md" 2^>nul ^| find /c /v ""') do set COUNT_MD=%%a
if "%COUNT_PDF%"=="" set COUNT_PDF=0
if "%COUNT_MD%"=="" set COUNT_MD=0

REM ====================================================
REM 6. Comprimir PDFs
REM ====================================================
echo.
echo Comprimiendo PDFs a %UNIHOLOG_ZIP%...

if exist "%UNIHOLOG_ZIP%" del "%UNIHOLOG_ZIP%" 2>nul
powershell -command "Compress-Archive -Path '%ZENODO_DIR%\*.pdf' -DestinationPath '%UNIHOLOG_ZIP%' -Force" 2>nul

if errorlevel 1 (
    echo Error al crear ZIP
    pause
    exit /b 1
)

REM ====================================================
REM 7. Resumen
REM ====================================================
echo.
echo ====================================================
echo Completado
echo ====================================================
echo PDFs copiados: %COUNT_PDF%
echo MDs copiados: %COUNT_MD%
echo ZIP generado: %UNIHOLOG_ZIP%
echo.
echo Sube %UNIHOLOG_ZIP% a Zenodo
echo ====================================================
pause