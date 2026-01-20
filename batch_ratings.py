#!/usr/bin/env python3
"""
Script para procesar calificaciones en lote
Lee y escribe calificaciones en archivos de audio (MP3, FLAC, WAV)
"""

import os
import sys
import json
from pathlib import Path
from mutagen.mp3 import MP3
from mutagen.flac import FLAC
from mutagen.wave import WAVE
from mutagen.id3 import ID3, POPM

def get_rating(file_path):
    """Lee la calificación actual de un archivo"""
    try:
        if file_path.suffix.lower() == '.mp3':
            audio = MP3(file_path)
            if audio.tags:
                for tag in audio.tags.values():
                    if isinstance(tag, POPM):
                        return round((tag.rating / 255) * 5)
        elif file_path.suffix.lower() == '.flac':
            audio = FLAC(file_path)
            if 'RATING' in audio:
                return int(audio['RATING'][0])
        elif file_path.suffix.lower() == '.wav':
            audio = WAVE(file_path)
            if audio.tags and 'RATING' in audio.tags:
                return int(audio.tags['RATING'][0])
    except:
        pass
    return None

def set_rating(file_path, rating):
    """Escribe una calificación en el archivo"""
    try:
        if not 0 <= rating <= 5:
            return False
        
        if file_path.suffix.lower() == '.mp3':
            audio = MP3(file_path)
            if audio.tags is None:
                audio.add_tags()
            rating_255 = round((rating / 5) * 255)
            audio.tags.add(POPM(email="user@example.com", rating=rating_255, count=0))
            audio.save()
            return True
        elif file_path.suffix.lower() == '.flac':
            audio = FLAC(file_path)
            audio['RATING'] = str(rating)
            audio.save()
            return True
        elif file_path.suffix.lower() == '.wav':
            audio = WAVE(file_path)
            if audio.tags is None:
                audio.add_tags()
            audio.tags['RATING'] = str(rating)
            audio.save()
            return True
    except:
        return False

def scan_folder(folder_path):
    """Escanea una carpeta y lista todas las calificaciones"""
    folder = Path(folder_path)
    results = []
    
    for file in sorted(folder.rglob("*")):
        if file.suffix.lower() in ['.mp3', '.flac', '.wav']:
            rating = get_rating(file)
            results.append({
                'file': file.name,
                'path': str(file),
                'rating': rating
            })
    
    return results

def export_ratings(folder_path, output_file="ratings.json"):
    """Exporta todas las calificaciones a un JSON"""
    results = scan_folder(folder_path)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"✓ Exportado a {output_file}")
    print(f"  Archivos encontrados: {len(results)}")
    return results

def import_ratings(json_file):
    """Importa calificaciones desde un JSON"""
    with open(json_file, 'r', encoding='utf-8') as f:
        ratings = json.load(f)
    
    updated = 0
    for item in ratings:
        if Path(item['path']).exists() and item['rating']:
            if set_rating(Path(item['path']), item['rating']):
                updated += 1
    
    print(f"✓ Actualizadas {updated}/{len(ratings)} calificaciones")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python batch_ratings.py export <carpeta> [salida.json]")
        print("  python batch_ratings.py import <archivo.json>")
        print("  python batch_ratings.py list <carpeta>")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "export":
        folder = sys.argv[2]
        output = sys.argv[3] if len(sys.argv) > 3 else "ratings.json"
        export_ratings(folder, output)
    
    elif command == "import":
        json_file = sys.argv[2]
        import_ratings(json_file)
    
    elif command == "list":
        folder = sys.argv[2]
        results = scan_folder(folder)
        for r in results:
            rating_str = f"{r['rating']}/5" if r['rating'] else "Sin calificar"
            print(f"{r['file']:<50} {rating_str}")
