#!/usr/bin/env python3
"""
🎵 MIGRADOR COMPLETO: WMP → Strawberry Player (Linux)
Interfaz principal para gestionar calificaciones de audio
"""

import sys
import os
import subprocess
from pathlib import Path

def print_menu():
    print("\n" + "="*70)
    print("🎵 MIGRADOR DE CALIFICACIONES WMP → STRAWBERRY")
    print("="*70)
    print("\n📋 OPCIONES:")
    print("  1. 📊 Escanear carpeta (generar reporte)")
    print("  2. ⭐ Aplicar calificación a todos los archivos")
    print("  3. 🔍 Ver calificación de un archivo")
    print("  4. ✏️  Cambiar calificación de un archivo")
    print("  5. 📤 Exportar reporte completo")
    print("  6. ℹ️  Información y ayuda")
    print("  0. ❌ Salir")
    print("\n" + "="*70)

def print_help():
    print("""
📖 INFORMACIÓN:

Este migrador permite transferir calificaciones de Windows Media Player
a los metadatos de archivos de audio (MP3, FLAC, WAV) para usarlos
en Strawberry Player en Linux.

🎯 FLUJO TÍPICO:
  1. Escanea tu carpeta de música (genera estadísticas)
  2. Aplica calificaciones masivas si es necesario
  3. Verifica los cambios en los archivos
  4. Copia los archivos a Linux y abre en Strawberry

⭐ ESCALA DE CALIFICACIONES:
  0★ = Sin calificar / No me gusta
  1★ = Malo
  2★ = Regular
  3★ = Bueno
  4★ = Muy bueno
  5★ = Excelente / Favorito

🔧 FORMATOS SOPORTADOS:
  • MP3 (etiqueta ID3v2 POPM)
  • FLAC (Vorbis RATING)
  • WAV (Metadata block)

📚 COMPATIBILIDAD:
  ✓ Windows Media Player
  ✓ Strawberry Player (Linux)
  ✓ foobar2000
  ✓ MediaMonkey
    """)

def scan_folder():
    folder = input("\n📁 Ingresa la ruta de la carpeta: ").strip().strip('"')
    if not Path(folder).exists():
        print(f"❌ Carpeta no encontrada: {folder}")
        return
    
    print("\n⏳ Escaneando...")
    result = subprocess.run(
        [sys.executable, "migrate_ratings.py", "scan", folder, "export"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    if result.stderr and "WARNING" not in result.stderr:
        print(f"⚠️  {result.stderr}")

def apply_ratings():
    folder = input("\n📁 Ingresa la ruta de la carpeta: ").strip().strip('"')
    if not Path(folder).exists():
        print(f"❌ Carpeta no encontrada: {folder}")
        return
    
    try:
        rating = int(input("⭐ Calificación a aplicar (0-5): ").strip())
        if not 0 <= rating <= 5:
            print("❌ La calificación debe estar entre 0 y 5")
            return
        
        confirm = input(f"\n⚠️  ¿Aplicar {rating}★ a TODOS los archivos? (s/n): ").lower()
        if confirm != 's':
            print("❌ Operación cancelada")
            return
        
        print("\n⏳ Procesando...")
        result = subprocess.run(
            [sys.executable, "apply_ratings.py", folder, str(rating)],
            capture_output=True,
            text=True
        )
        print(result.stdout)
    except ValueError:
        print("❌ Por favor ingresa un número válido")

def get_file_rating():
    file_path = input("\n📄 Ruta del archivo: ").strip().strip('"')
    if not Path(file_path).exists():
        print(f"❌ Archivo no encontrado: {file_path}")
        return
    
    result = subprocess.run(
        [sys.executable, "manage_ratings.py"],
        input="2\n3\n",
        capture_output=True,
        text=True
    )
    print(result.stdout)

def main_menu():
    while True:
        print_menu()
        choice = input("👉 Selecciona una opción: ").strip()
        
        if choice == "1":
            scan_folder()
        elif choice == "2":
            apply_ratings()
        elif choice == "3":
            get_file_rating()
        elif choice == "5":
            scan_folder()
        elif choice == "6":
            print_help()
        elif choice == "0":
            print("\n👋 ¡Hasta luego!")
            sys.exit(0)
        else:
            print("\n❌ Opción no válida")

if __name__ == "__main__":
    # Verificar si existe mutagen
    try:
        import mutagen
    except ImportError:
        print("⏳ Instalando dependencias necesarias...")
        os.system(f"{sys.executable} -m pip install mutagen -q")
    
    main_menu()
