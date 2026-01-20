@echo off
REM 🎵 Migrador de Calificaciones WMP → Strawberry
REM Inicio rápido para Windows

color 0A
title Migrador de Calificaciones de Audio

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║  🎵 MIGRADOR DE CALIFICACIONES: WMP → STRAWBERRY      ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo ❌ ERROR: Python no está instalado o no está en PATH
    echo.
    echo Por favor, instala Python desde: https://www.python.org
    echo Asegúrate de marcar "Add Python to PATH" durante la instalación
    echo.
    pause
    exit /b 1
)

echo ✓ Python detectado
echo.

REM Instalar mutagen si no está disponible
python -c "import mutagen" >nul 2>&1
if errorlevel 1 (
    echo ⏳ Instalando dependencias (mutagen)...
    python -m pip install mutagen -q
    if errorlevel 1 (
        color 0C
        echo ❌ Error al instalar mutagen
        pause
        exit /b 1
    )
    echo ✓ Dependencias instaladas
)

echo.
echo 📋 SELECCIONA UNA OPCIÓN:
echo.
echo   1) 🎮 Interfaz Principal (Recomendado)
echo   2) 📊 Escanear Carpeta
echo   3) ⭐ Aplicar Calificación
echo   4) 📖 Tutorial Paso a Paso
echo   5) 🔧 Gestionar un Archivo Individual
echo   6) 📚 Leer Documentación (README)
echo   0) ❌ Salir
echo.
set /p choice="Opción: "

if "%choice%"=="1" (
    python main.py
) else if "%choice%"=="2" (
    set /p folder="Ingresa la ruta de la carpeta: "
    python migrate_ratings.py scan "%folder%"
) else if "%choice%"=="3" (
    set /p folder="Ingresa la ruta de la carpeta: "
    set /p rating="Calificación (0-5): "
    python apply_ratings.py "%folder%" %rating%
) else if "%choice%"=="4" (
    python tutorial.py
) else if "%choice%"=="5" (
    python manage_ratings.py
) else if "%choice%"=="6" (
    if exist README.md (
        more README.md
    ) else (
        echo README.md no encontrado
    )
) else if "%choice%"=="0" (
    echo Hasta luego!
    exit /b 0
) else (
    echo Opción no válida
)

echo.
pause
