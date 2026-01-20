#!/usr/bin/env python3
"""
Script para leer y escribir calificaciones en archivos de audio (MP3, FLAC, WAV)
Compatible con Strawberry Player en Linux
"""

import os
import sys
from pathlib import Path

try:
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import ID3, POPM
except ImportError:
    print("Instalando dependencias necesarias...")
    os.system(f"{sys.executable} -m pip install mutagen")
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import ID3, POPM

def get_rating(file_path):
    """Lee la calificación actual de un archivo de audio"""
    file_path = Path(file_path)
    
    if not file_path.exists():
        return None, f"Archivo no encontrado: {file_path}"
    
    try:
        if file_path.suffix.lower() == '.mp3':
            audio = MP3(file_path)
            # Buscar POPM (Popular Meter) en ID3
            for tag in audio.tags.values() if audio.tags else []:
                if isinstance(tag, POPM):
                    # POPM rating: 0-255, convertir a escala 0-5
                    rating_255 = tag.rating
                    rating_5 = round((rating_255 / 255) * 5)
                    return rating_5, f"Calificación actual (de 5): {rating_5}/5"
            return None, "Sin calificación en ID3 POPM"
        
        elif file_path.suffix.lower() == '.flac':
            audio = FLAC(file_path)
            if 'RATING' in audio:
                return int(audio['RATING'][0]), f"Calificación actual: {audio['RATING'][0]}/5"
            return None, "Sin calificación en FLAC"
        
        elif file_path.suffix.lower() == '.wav':
            audio = WAVE(file_path)
            if audio.tags and 'RATING' in audio.tags:
                return int(audio.tags['RATING'][0]), f"Calificación actual: {audio.tags['RATING'][0]}/5"
            return None, "Sin calificación en WAV"
    
    except Exception as e:
        return None, f"Error: {str(e)}"

def set_rating(file_path, rating):
    """Escribe una calificación en un archivo de audio (0-5)"""
    file_path = Path(file_path)
    
    if not 0 <= rating <= 5:
        return False, "La calificación debe estar entre 0 y 5"
    
    if not file_path.exists():
        return False, f"Archivo no encontrado: {file_path}"
    
    try:
        if file_path.suffix.lower() == '.mp3':
            audio = MP3(file_path)
            if audio.tags is None:
                from mutagen.id3 import ID3
                audio.add_tags()
            
            # Convertir escala 0-5 a 0-255
            rating_255 = round((rating / 5) * 255)
            audio.tags.add(POPM(email="user@example.com", rating=rating_255, count=0))
            audio.save()
            return True, f"Calificación {rating}/5 guardada en {file_path.name}"
        
        elif file_path.suffix.lower() == '.flac':
            audio = FLAC(file_path)
            audio['RATING'] = str(rating)
            audio.save()
            return True, f"Calificación {rating}/5 guardada en {file_path.name}"
        
        elif file_path.suffix.lower() == '.wav':
            audio = WAVE(file_path)
            if audio.tags is None:
                from mutagen.wave import WAVE
                audio.add_tags()
            audio.tags['RATING'] = str(rating)
            audio.save()
            return True, f"Calificación {rating}/5 guardada en {file_path.name}"
    
    except Exception as e:
        return False, f"Error al guardar: {str(e)}"

if __name__ == "__main__":
    # Archivo de prueba
    test_file = Path(__file__).parent / "03 A View to a Kill.mp3"
    
    print("=" * 60)
    print("Gestor de Calificaciones de Audio")
    print("=" * 60)
    print()
    
    # Leer calificación actual
    rating, msg = get_rating(test_file)
    print(f"📎 Archivo: {test_file.name}")
    print(f"   {msg}")
    print()
    
    # Menú de opciones
    while True:
        print("Opciones:")
        print("  1. Asignar calificación (0-5)")
        print("  2. Leer calificación actual")
        print("  3. Salir")
        print()
        
        choice = input("Selecciona una opción (1-3): ").strip()
        
        if choice == "1":
            try:
                new_rating = int(input("Ingresa la calificación (0-5): "))
                success, msg = set_rating(test_file, new_rating)
                print(f"\n✓ {msg}\n" if success else f"\n✗ {msg}\n")
            except ValueError:
                print("\n✗ Por favor ingresa un número entre 0 y 5\n")
        
        elif choice == "2":
            rating, msg = get_rating(test_file)
            print(f"\n📎 {test_file.name}")
            print(f"   {msg}\n")
        
        elif choice == "3":
            print("¡Hasta luego!")
            break
        
        else:
            print("\n✗ Opción inválida\n")
