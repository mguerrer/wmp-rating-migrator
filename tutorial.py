#!/usr/bin/env python3
"""
🎯 GUÍA PASO A PASO: Migración WMP → Strawberry
Script de demostración y tutorial
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

def print_header(text):
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def print_step(num, text):
    print(f"{'─'*70}")
    print(f"PASO {num}: {text}")
    print(f"{'─'*70}\n")

def main():
    print_header("🎵 MIGRADOR DE CALIFICACIONES WMP → STRAWBERRY")
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
    
    # PASO 1: Escaneo
    print_step(1, "ESCANEAR BIBLIOTECA ACTUAL")
    print("""
📊 Vamos a escanear tu carpeta de música para ver:
   • Cuántos archivos tienes
   • Cuáles tienen calificación
   • Distribución por formato (MP3, FLAC, WAV)
    """)
    
    folder = input("📁 Ingresa la ruta de tu carpeta de música\n   (ej: D:\\Music\\01-Base de datos): ").strip().strip('"')
    
    if not Path(folder).exists():
        print(f"\n❌ ERROR: Carpeta no encontrada: {folder}")
        return
    
    print(f"\n⏳ Escaneando {folder}...\n")
    subprocess.run([sys.executable, "migrate_ratings.py", "scan", folder])
    
    # PASO 2: Mostrar estado actual
    print_step(2, "REVISAR ESTADO ACTUAL")
    print("""
El reporte anterior muestra:
   ✓ Total de archivos
   ✓ Cuántos tienen calificación
   ✓ Distribución de estrellas (★)
   ✓ Tipo de formato

💡 PRÓXIMO PASO:
   Si hay archivos sin calificar, puedes asignarles
   una calificación (0-5) automáticamente.
    """)
    
    # PASO 3: Aplicar calificaciones
    apply = input("\n¿Quieres aplicar una calificación masiva? (s/n): ").lower()
    
    if apply == 's':
        print_step(3, "APLICAR CALIFICACIÓN MASIVA")
        print("""
⭐ ESCALA DE CALIFICACIONES:
   0 = Sin calificar / No me gusta
   1 = Malo
   2 = Regular
   3 = Bueno (recomendado para empezar)
   4 = Muy bueno
   5 = Excelente / Favorito
        """)
        
        try:
            rating = int(input("¿Qué calificación aplicar? (0-5): ").strip())
            
            if not 0 <= rating <= 5:
                print("❌ ERROR: Debe estar entre 0 y 5")
                return
            
            confirm = input(f"\n⚠️  ¿Aplicar {rating}★ a TODOS los archivos? (s/n): ").lower()
            
            if confirm == 's':
                print(f"\n⏳ Aplicando {rating}★ a todos los archivos...")
                subprocess.run([sys.executable, "apply_ratings.py", folder, str(rating)])
            else:
                print("✓ Operación cancelada")
        
        except ValueError:
            print("❌ ERROR: Ingresa un número válido")
            return
    
    # PASO 4: Verificar cambios
    print_step(4, "VERIFICAR CAMBIOS")
    
    verify = input("¿Quieres escanear nuevamente para verificar? (s/n): ").lower()
    
    if verify == 's':
        print(f"\n⏳ Re-escaneando...\n")
        subprocess.run([sys.executable, "migrate_ratings.py", "scan", folder])
    
    # PASO 5: Migración a Linux
    print_step(5, "MIGRACIÓN A LINUX (Strawberry Player)")
    print("""
🐧 INSTRUCCIONES PARA LINUX:

1. COPIAR ARCHIVOS:
   • Conecta tu disco o copia la carpeta a Linux
   • Colócalos en: /home/usuario/Música/

2. INSTALAR STRAWBERRY:
   Ubuntu/Debian:  sudo apt install strawberry
   Fedora:         sudo dnf install strawberry
   Arch:           sudo pacman -S strawberry

3. ABRIR EN STRAWBERRY:
   • Abre Strawberry Player
   • Menú: Herramientas → Agregar carpeta de música
   • Selecciona /home/usuario/Música/
   • Esperan a que termine el escaneo

4. VER CALIFICACIONES:
   • Las calificaciones aparecerán automáticamente
   • Click derecho en canción → Propiedades
   • Verás las estrellas (★) que asignaste

💡 ¿POR QUÉ FUNCIONA?
   Strawberry lee los metadatos estándar de audio:
   • MP3: Etiqueta POPM (ID3v2)
   • FLAC: Campo Vorbis RATING
   • WAV: Metadata block RATING
   
   Los scripts escriben exactamente en estos campos,
   por eso Strawberry puede leer las calificaciones.
    """)
    
    # PASO 6: Resumen final
    print_step(6, "RESUMEN Y PRÓXIMOS PASOS")
    print("""
✅ ¿QUÉ HEMOS HECHO?

   1. ✓ Escaneamos tu biblioteca WMP
   2. ✓ Identificamos archivos sin calificar
   3. ✓ Aplicamos calificaciones masivas
   4. ✓ Verificamos los cambios

📚 ARCHIVOS ÚTILES EN ESTA CARPETA:

   main.py              → Interfaz principal (usar siempre)
   migrate_ratings.py   → Generar reportes detallados
   apply_ratings.py     → Aplicar masivamente
   manage_ratings.py    → Gestionar archivo individual
   README.md            → Documentación completa

🎯 PRÓXIMOS PASOS:

   1. Copia la carpeta a tu disco Linux
   2. Abre Strawberry Player
   3. Importa la carpeta de música
   4. Disfruta tus canciones con las calificaciones

📞 AYUDA:
   • python main.py          → Menú interactivo
   • cat README.md           → Documentación completa
   • python -m pip install mutagen  → Si tienes errores

¡Listo! ¿Necesitas ayuda con algo más?
    """)
    
    print("="*70 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Operación cancelada por el usuario")
        sys.exit(0)
