@echo off
REM Script para construir el ejecutable de Windows

echo ========================================
echo Construyendo Extractor de Aeronaves
echo ========================================
echo.

REM Verificar que Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    pause
    exit /b 1
)

echo [1/4] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: No se pudieron instalar las dependencias
    pause
    exit /b 1
)

echo.
echo [2/4] Instalando PyInstaller...
pip install pyinstaller
if errorlevel 1 (
    echo ERROR: No se pudo instalar PyInstaller
    pause
    exit /b 1
)

echo.
echo [3/4] Construyendo ejecutable...
pyinstaller --clean extractor.spec
if errorlevel 1 (
    echo ERROR: No se pudo construir el ejecutable
    pause
    exit /b 1
)

echo.
echo [4/4] Limpiando archivos temporales...
rmdir /s /q build 2>nul

echo.
echo ========================================
echo COMPILACION COMPLETADA
echo ========================================
echo.
echo El ejecutable se encuentra en: dist\ExtractorAeronaves.exe
echo.
pause
