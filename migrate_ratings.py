#!/usr/bin/env python3
"""
Migrador de Calificaciones WMP → Strawberry Player Linux
Procesa archivos de audio MP3, FLAC y WAV en lote
Soporta estándares: POPM (ID3), RATING (Vorbis)
"""

import os
import sys
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

try:
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import ID3, POPM
except ImportError:
    print("❌ Instalando mutagen...")
    os.system(f"{sys.executable} -m pip install mutagen -q")
    from mutagen.mp3 import MP3
    from mutagen.flac import FLAC
    from mutagen.wave import WAVE
    from mutagen.id3 import ID3, POPM

class RatingMigrator:
    def __init__(self, folder_path):
        self.folder = Path(folder_path)
        self.stats = {
            'total': 0,
            'with_rating': 0,
            'without_rating': 0,
            'by_rating': defaultdict(int),
            'by_format': defaultdict(int),
            'errors': []
        }
    
    def get_rating(self, file_path):
        """Lee la calificación de un archivo (0-5)"""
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
        except Exception as e:
            self.stats['errors'].append(f"{file_path.name}: {str(e)}")
        return None
    
    def set_rating(self, file_path, rating):
        """Escribe una calificación en el archivo (0-5)"""
        if not 0 <= rating <= 5:
            return False
        
        try:
            if file_path.suffix.lower() == '.mp3':
                audio = MP3(file_path)
                if audio.tags is None:
                    audio.add_tags()
                rating_255 = round((rating / 5) * 255)
                audio.tags.add(POPM(email="strawberry@example.com", rating=rating_255, count=1))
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
        except Exception as e:
            self.stats['errors'].append(f"{file_path.name}: {str(e)}")
        
        return False
    
    def scan_folder(self):
        """Escanea la carpeta y recolecta información"""
        files = list(self.folder.rglob("*"))
        audio_files = [f for f in files if f.suffix.lower() in ['.mp3', '.flac', '.wav']]
        
        print(f"\n{'='*70}")
        print(f"📁 Escaneando: {self.folder.name}")
        print(f"{'='*70}\n")
        
        results = []
        for i, file in enumerate(sorted(audio_files), 1):
            rating = self.get_rating(file)
            file_format = file.suffix.lower()[1:].upper()
            
            self.stats['total'] += 1
            self.stats['by_format'][file_format] += 1
            
            if rating is not None:
                self.stats['with_rating'] += 1
                self.stats['by_rating'][rating] += 1
            else:
                self.stats['without_rating'] += 1
            
            # Mostrar progreso cada 25 archivos
            if i % 25 == 0:
                print(f"  Procesados {i}/{len(audio_files)} archivos...")
            
            results.append({
                'file': file.name,
                'path': str(file),
                'rating': rating,
                'format': file_format,
                'relative_path': str(file.relative_to(self.folder))
            })
        
        return results
    
    def generate_report(self, results):
        """Genera un reporte de estado"""
        print(f"\n{'='*70}")
        print(f"📊 REPORTE DE ESCANEO")
        print(f"{'='*70}\n")
        
        print(f"✓ Total de archivos: {self.stats['total']}")
        print(f"✓ Con calificación: {self.stats['with_rating']}")
        print(f"✓ Sin calificación: {self.stats['without_rating']}")
        
        print(f"\n📀 Por formato:")
        for fmt, count in sorted(self.stats['by_format'].items()):
            print(f"   • {fmt}: {count}")
        
        if self.stats['by_rating']:
            print(f"\n⭐ Distribución de calificaciones:")
            for rating in sorted(self.stats['by_rating'].keys()):
                count = self.stats['by_rating'][rating]
                bar = "█" * count
                print(f"   {rating}★: {count:3d} {bar}")
        
        if self.stats['errors']:
            print(f"\n⚠️  Errores ({len(self.stats['errors'])}):")
            for err in self.stats['errors'][:5]:  # Mostrar primeros 5
                print(f"   • {err}")
            if len(self.stats['errors']) > 5:
                print(f"   ... y {len(self.stats['errors']) - 5} más")
        
        return results
    
    def export_to_json(self, results, filename="ratings_report.json"):
        """Exporta el reporte a JSON"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'folder': str(self.folder),
            'statistics': {
                'total': self.stats['total'],
                'with_rating': self.stats['with_rating'],
                'without_rating': self.stats['without_rating'],
                'by_rating': dict(self.stats['by_rating']),
                'by_format': dict(self.stats['by_format']),
                'errors_count': len(self.stats['errors'])
            },
            'files': results
        }
        
        output_path = Path(filename)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Reporte guardado: {output_path.name}")
        return output_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python migrate_ratings.py scan <carpeta>")
        print("  python migrate_ratings.py export <carpeta> [salida.json]")
        print("\nEjemplo:")
        print('  python migrate_ratings.py scan "C:\\Users\\ROG\\OneDrive\\Documents\\WMP tags\\AC-DC"')
        sys.exit(1)
    
    command = sys.argv[1]
    folder = sys.argv[2] if len(sys.argv) > 2 else "."
    
    migrator = RatingMigrator(folder)
    results = migrator.scan_folder()
    migrator.generate_report(results)
    
    if command == "export":
        output_file = sys.argv[3] if len(sys.argv) > 3 else "ratings_report.json"
        migrator.export_to_json(results, output_file)
    
    print("\n" + "="*70 + "\n")
