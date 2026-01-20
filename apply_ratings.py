#!/usr/bin/env python3
"""
Herramienta para aplicar calificaciones masivas a archivos de audio
Compatible con WMP → Strawberry Player
"""

import sys
from pathlib import Path

try:
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import POPM
except ImportError:
    import os
    os.system(f"{sys.executable} -m pip install mutagen -q")
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import POPM

class BulkRatingApplier:
    def __init__(self, folder_path):
        self.folder = Path(folder_path)
    
    def apply_rating(self, file_path, rating):
        """Aplica una calificación a un archivo"""
        if not 0 <= rating <= 5:
            return False, "Calificación fuera de rango (0-5)"
        
        try:
            if file_path.suffix.lower() == '.mp3':
                audio = MP3(file_path)
                if audio.tags is None:
                    audio.add_tags()
                rating_255 = round((rating / 5) * 255)
                audio.tags.add(POPM(email="strawberry@example.com", rating=rating_255, count=1))
                audio.save()
            elif file_path.suffix.lower() == '.flac':
                audio = FLAC(file_path)
                audio['RATING'] = str(rating)
                audio.save()
            elif file_path.suffix.lower() == '.wav':
                audio = WAVE(file_path)
                if audio.tags is None:
                    audio.add_tags()
                audio.tags['RATING'] = str(rating)
                audio.save()
            else:
                return False, f"Formato no soportado: {file_path.suffix}"
            
            return True, f"Calificación {rating}★ aplicada"
        
        except Exception as e:
            return False, str(e)
    
    def apply_to_all(self, rating):
        """Aplica la misma calificación a todos los archivos"""
        files = list(self.folder.rglob("*"))
        audio_files = [f for f in files if f.suffix.lower() in ['.mp3', '.flac', '.wav']]
        
        print(f"\n⚠️  Aplicando {rating}★ a {len(audio_files)} archivos...")
        print(f"Carpeta: {self.folder}\n")
        
        success = 0
        for i, file in enumerate(sorted(audio_files), 1):
            ok, msg = self.apply_rating(file, rating)
            if ok:
                success += 1
            if i % 50 == 0:
                print(f"  ✓ {i}/{len(audio_files)} procesados...")
        
        print(f"\n✓ Completado: {success}/{len(audio_files)} archivos actualizados\n")
        return success, len(audio_files)
    
    def apply_by_album(self, ratings_dict):
        """Aplica calificaciones específicas por álbum/carpeta"""
        # ratings_dict: {"album_name": rating, ...}
        total = 0
        success = 0
        
        for album_name, rating in ratings_dict.items():
            album_folder = self.folder / album_name
            if not album_folder.exists():
                print(f"⚠️  Carpeta no encontrada: {album_name}")
                continue
            
            files = list(album_folder.rglob("*"))
            audio_files = [f for f in files if f.suffix.lower() in ['.mp3', '.flac', '.wav']]
            
            print(f"📀 {album_name}: aplicando {rating}★ a {len(audio_files)} archivos...")
            
            for file in audio_files:
                total += 1
                ok, msg = self.apply_rating(file, rating)
                if ok:
                    success += 1
        
        print(f"\n✓ Completado: {success}/{total} archivos actualizados\n")
        return success, total

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python apply_ratings.py <carpeta> <rating>")
        print("  Aplica la misma calificación (0-5) a todos los archivos\n")
        print("Ejemplo:")
        print('  python apply_ratings.py "AC-DC" 4')
        print('  Aplicará 4★ a todos los archivos de AC-DC\n')
        sys.exit(1)
    
    folder = sys.argv[1]
    rating = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    
    applier = BulkRatingApplier(folder)
    applier.apply_to_all(rating)
