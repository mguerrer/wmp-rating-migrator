#!/bin/bash
# Script para conectar el repositorio local con GitHub
# Este archivo explica cómo subir el proyecto a GitHub

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║  🚀 Conectar Repositorio Local con GitHub                     ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# PASO 1: Crear repositorio en GitHub
echo "PASO 1: Crear repositorio en GitHub"
echo "═════════════════════════════════════════════════════════════════"
echo ""
echo "1. Abre: https://github.com/new"
echo "2. Ingresa el nombre: wmp-rating-migrator"
echo "3. Descripción: Migrate WMP ratings to Strawberry Player"
echo "4. Elige: Public (si quieres compartir) o Private"
echo "5. NO inicialices con README (ya lo tenemos)"
echo "6. Click en 'Create repository'"
echo ""
read -p "Presiona Enter cuando hayas creado el repositorio en GitHub..."
echo ""

# PASO 2: Conectar con GitHub
echo "PASO 2: Conectar repositorio local con GitHub"
echo "═════════════════════════════════════════════════════════════════"
echo ""
echo "Ingresa tu usuario de GitHub:"
read GITHUB_USER
echo ""
echo "Ingresa el nombre del repositorio:"
read REPO_NAME
echo ""

# PASO 3: Agregar origin
echo "Conectando..."
git remote add origin https://github.com/${GITHUB_USER}/${REPO_NAME}.git

# PASO 4: Cambiar rama a main (opcional)
git branch -M main

# PASO 5: Hacer push
echo ""
echo "PASO 3: Subiendo código a GitHub"
echo "═════════════════════════════════════════════════════════════════"
echo ""
echo "Ingresa tu token de GitHub (o deja vacío para usar HTTP):"
echo "Token: " 
read -s TOKEN
echo ""

if [ -z "$TOKEN" ]; then
    echo "Usando HTTPS. Se te pedirá la contraseña."
    git push -u origin main
else
    echo "Usando token..."
    git push -u origin main
fi

echo ""
echo "✅ ¡Listo! Tu código está en GitHub"
echo ""
echo "URL del repositorio:"
echo "https://github.com/${GITHUB_USER}/${REPO_NAME}"
echo ""
