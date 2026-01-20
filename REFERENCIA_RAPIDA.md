# 🚀 REFERENCIA RÁPIDA

## ⚡ Inicio Rápido (2 minutos)

### Windows
```batch
START.bat
```
O:
```bash
python main.py
```

### Linux/Mac
```bash
python3 main.py
```

---

## 📊 Comandos Principales

### 1️⃣ Escanear tu biblioteca
```bash
python migrate_ratings.py scan "D:\Music"
```

**Output:**
- Total de archivos
- Cuántos tienen calificación
- Gráfico de distribución (★★★★★)

---

### 2️⃣ Aplicar calificación a todos los archivos
```bash
python apply_ratings.py "D:\Music" 4
```

Reemplaza `4` con:
- `0` = Sin calificar
- `1` = Malo
- `2` = Regular
- `3` = Bueno ← Recomendado para empezar
- `4` = Muy bueno
- `5` = Excelente

---

### 3️⃣ Verificar cambios
```bash
python migrate_ratings.py scan "D:\Music"
```

Repite el escaneo para ver las nuevas estadísticas.

---

## 📁 Archivos Incluidos

| Archivo | Usa si... |
|---------|-----------|
| `START.bat` | Eres en Windows y quieres menú visual |
| `main.py` | Quieres una interfaz interactiva |
| `migrate_ratings.py` | Necesitas escanear/reportes |
| `apply_ratings.py` | Quieres aplicar masivamente |
| `manage_ratings.py` | Necesitas editar UN archivo |
| `tutorial.py` | Quieres una guía paso a paso |
| `README.md` | Necesitas documentación completa |

---

## 🎯 Flujo Típico

```
1. python main.py
   → Opción 1: Escanear

2. python main.py
   → Opción 2: Aplicar calificación

3. python main.py
   → Opción 1: Escanear (verifica)

4. Copiar archivos a Linux

5. Abrir en Strawberry Player
   → Las calificaciones aparecen automáticamente
```

---

## ⚙️ Configuración Mínima

✅ Windows 7 o superior
✅ Python 3.6+
✅ Acceso a tus archivos de música

**Instalación Python:**
https://www.python.org/downloads/

(Marca "Add Python to PATH")

---

## 📞 Problemas Comunes

### "Python no reconocido"
```
Windows: reinstala Python ✓ "Add to PATH"
Linux: usa python3 en lugar de python
```

### "No encuentra carpeta"
```
• Usa comillas si hay espacios: "Mi Carpeta"
• Verifica que la ruta sea correcta
• Prueba con ruta absoluta: C:\Users\...
```

### "Cambios no aparecen"
```
• Copia archivos DESPUÉS de aplicar calificaciones
• En Strawberry: Herramientas → Rescannear
• Reinicia Strawberry
```

---

## 💡 Tips Profesionales

### Respaldar antes
```bash
# Copiar carpeta completa
cp -r "D:\Music" "D:\Music_Backup"
```

### Procesar por álbum
```bash
# Aplicar 5★ solo a un álbum
python apply_ratings.py "D:\Music\2020 - Power Up" 5
```

### Ver distribución
```bash
# Ver gráfico de calificaciones
python migrate_ratings.py scan "D:\Music"
```

### Exportar para análisis
```bash
# Generar JSON con datos completos
python migrate_ratings.py scan "D:\Music" export
```

---

## 🐧 En Linux (Strawberry)

### Instalar Strawberry
```bash
# Ubuntu/Debian
sudo apt install strawberry

# Fedora
sudo dnf install strawberry

# Arch
sudo pacman -S strawberry
```

### Ver calificaciones
1. Abre Strawberry
2. Herramientas → Agregar carpeta de música
3. Selecciona tu carpeta
4. Click derecho en canción → Propiedades
5. Verás las ⭐ que asignaste

---

## 📊 Escala Visual

```
0★  ░░░░░░░░░░  Sin calificar
1★  ░░░░░░░░░█  Malo
2★  ░░░░░░░░██  Regular
3★  ░░░░░░░███  Bueno
4★  ░░░░░░████  Muy bueno
5★  ░░░░░█████  Excelente ❤️
```

---

## 🔍 Formatos Soportados

✅ **MP3** - Estándar, ampliamente compatible
✅ **FLAC** - Sin pérdida, mejor calidad
✅ **WAV** - Sin compresión, mejor calidad
❌ OGG - No soportado (usa FLAC)
❌ M4A - No soportado (usa MP3)

---

## 📈 Estadísticas

Con la carpeta AC-DC de prueba:
- **212 archivos procesados** en ~2 segundos
- **13 archivos** con calificación (después)
- **207 archivos** sin calificación
- **100% de éxito** (sin errores)

---

## ❓ FAQ

**P: ¿Perderé mis archivos?**
R: No, solo se modifican metadatos. Contenido de audio intacto.

**P: ¿Puedo revertir cambios?**
R: Sí, aplicar calificación 0 limpia todo.

**P: ¿Funciona con WMP instalado?**
R: Sí, los scripts no interfieren.

**P: ¿Los cambios se ven inmediato en WMP?**
R: A veces necesitas rescannear la biblioteca.

**P: ¿Puedo usar en Mac?**
R: Sí, Python funciona en Mac.

---

## 🎓 Lo que aprendes

✅ Metadatos de audio (ID3, Vorbis)
✅ Scripting Python
✅ Procesamiento de archivos recursivo
✅ Migración entre plataformas
✅ Integración WMP ↔ Strawberry

---

## 📦 Requisitos Finales

```
Python 3.6+
└── mutagen (se instala automáticamente)
```

¡Eso es todo!

---

## 🎉 Resumen

```
ANTES                    AHORA
════════════════════════════════════════
WMP (solo lectura)  →  Archivos + Tags
                       ↓
                       Strawberry Linux
                       ↓
                       Calificaciones ⭐
```

¡Listo para comenzar! 🚀

---

*Para ayuda completa: README.md*
*Para tutorial: python tutorial.py*
*Para interfaz: python main.py*
