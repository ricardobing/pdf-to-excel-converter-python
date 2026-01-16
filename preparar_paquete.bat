@echo off
REM Script para preparar el paquete completo para el cliente

echo ========================================
echo PREPARACION DEL PAQUETE PARA EL CLIENTE
echo ========================================
echo.

REM Crear carpeta de distribución
if not exist "PAQUETE_CLIENTE" mkdir PAQUETE_CLIENTE
echo [1/3] Carpeta de distribución creada...

REM Verificar que el ejecutable existe
if not exist "dist\ExtractorAeronaves.exe" (
    echo.
    echo ADVERTENCIA: El ejecutable no existe.
    echo Ejecute primero 'construir_ejecutable.bat' para generarlo.
    echo.
    pause
    exit /b 1
)

REM Copiar archivos necesarios
echo [2/3] Copiando archivos...
copy "dist\ExtractorAeronaves.exe" "PAQUETE_CLIENTE\" >nul
copy "MANUAL_USUARIO.md" "PAQUETE_CLIENTE\" >nul
copy "INSTRUCCIONES_RAPIDAS.txt" "PAQUETE_CLIENTE\" >nul
copy "README.md" "PAQUETE_CLIENTE\" >nul

REM Crear archivo de información
echo [3/3] Generando archivo de información...
(
echo ================================================
echo EXTRACTOR DE AERONAVES ANAC - PDF A EXCEL
echo ================================================
echo.
echo VERSION: 1.0
echo FECHA: %date%
echo.
echo CONTENIDO DEL PAQUETE:
echo - ExtractorAeronaves.exe : Aplicación principal
echo - MANUAL_USUARIO.md : Manual completo de usuario
echo - INSTRUCCIONES_RAPIDAS.txt : Guía rápida de uso
echo - README.md : Información del proyecto
echo.
echo REQUISITOS:
echo - Sistema Operativo: Windows 7 o superior
echo - Memoria RAM: Mínimo 2 GB
echo - No requiere Python instalado
echo.
echo INICIO RAPIDO:
echo 1. Ejecutar ExtractorAeronaves.exe
echo 2. Seleccionar archivo PDF del ANAC
echo 3. Elegir ubicación para el Excel
echo 4. Clic en PROCESAR ARCHIVO
echo 5. Esperar a que finalice
echo.
echo Para más información, consultar MANUAL_USUARIO.md
echo.
echo ================================================
) > "PAQUETE_CLIENTE\LEAME.txt"

echo.
echo ========================================
echo PAQUETE COMPLETADO
echo ========================================
echo.
echo El paquete para el cliente está en la carpeta: PAQUETE_CLIENTE\
echo.
echo Contenido:
dir /b PAQUETE_CLIENTE
echo.
echo Puede comprimir la carpeta PAQUETE_CLIENTE en un archivo ZIP
echo para enviarla al cliente.
echo.
pause
