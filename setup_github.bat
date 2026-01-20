@echo off
REM Script para conectar el repositorio local con GitHub (Windows)
REM Este archivo explica cómo subir el proyecto a GitHub

color 0A
title Conectar con GitHub

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  🚀 Conectar Repositorio Local con GitHub                     ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM PASO 1
echo PASO 1: Crear repositorio en GitHub
echo ═════════════════════════════════════════════════════════════════
echo.
echo Abre en tu navegador: https://github.com/new
echo.
echo Ingresa estos datos:
echo   • Repository name: wmp-rating-migrator
echo   • Description: Migrate WMP ratings to Strawberry Player
echo   • Visibility: Public (o Private si lo prefieres)
echo   • NO inicialices con README (ya lo tenemos)
echo.
echo Luego click en "Create repository"
echo.
pause
cls

REM PASO 2
echo PASO 2: Configurar conexión
echo ═════════════════════════════════════════════════════════════════
echo.
set /p GITHUB_USER="Tu usuario de GitHub: "
set /p REPO_NAME="Nombre del repositorio (ej: wmp-rating-migrator): "
echo.

REM PASO 3
echo Conectando...
git remote add origin https://github.com/%GITHUB_USER%/%REPO_NAME%.git
if errorlevel 1 (
    echo.
    echo ⚠️  Error: El remoto 'origin' ya existe
    echo Puede que ya esté conectado. Verifica con: git remote -v
    echo.
    pause
    exit /b 1
)
echo ✓ Remoto 'origin' agregado
echo.

REM PASO 4
git branch -M main
echo ✓ Rama cambiada a 'main'
echo.

REM PASO 5
echo PASO 3: Subiendo código a GitHub
echo ═════════════════════════════════════════════════════════════════
echo.
echo Ahora se subirá el código. Se puede pedir autenticación.
echo.
echo IMPORTANTE: 
echo • Usa tu usuario y contraseña/token de GitHub
echo • O usa un Personal Access Token si tienes 2FA activado
echo.
pause

git push -u origin main

if errorlevel 1 (
    echo.
    echo ❌ Error al subir. Posibles razones:
    echo   1. Credenciales incorrectas
    echo   2. El repositorio no existe en GitHub
    echo   3. No tienes permisos
    echo.
    pause
    exit /b 1
)

cls
echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║  ✅ ¡ÉXITO! Tu código está en GitHub                          ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.
echo URL del repositorio:
echo https://github.com/%GITHUB_USER%/%REPO_NAME%
echo.
echo Próximos pasos:
echo   1. Visita la URL anterior
echo   2. Agrega un archivo LICENSE (opcional)
echo   3. Personaliza la descripción del repositorio
echo   4. Comparte el enlace
echo.
echo Comandos útiles para futuras actualizaciones:
echo   git add .
echo   git commit -m "descripción del cambio"
echo   git push
echo.
pause
