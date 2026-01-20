# 🎵 Migrador de Calificaciones WMP → Strawberry Player

Herramienta completa para migrar calificaciones de **Windows Media Player** a archivos de audio (MP3, FLAC, WAV) para usarlos en **Strawberry Player** en Linux.

## 📋 Contenido

```
├── main.py                    # 🎮 Interfaz principal (COMIENZA AQUÍ)
├── migrate_ratings.py         # 📊 Escaneo y generación de reportes
├── apply_ratings.py           # ⭐ Aplicación masiva de calificaciones
├── manage_ratings.py          # 🔧 Gestión manual de un archivo
├── batch_ratings.py           # 📦 Procesamiento por lotes
└── README.md                  # 📖 Este archivo
```

## 🚀 Inicio Rápido

### 1. Primera vez: Escanear tu biblioteca

```bash
python main.py
# Opción 1: Escanear carpeta
# Ingresa: D:\Music\01-Base de datos
```

**Resultado:** Se genera un reporte con:
- Total de archivos
- Archivos con calificación actual
- Distribución de calificaciones (★★★★★)
- Archivos por formato (MP3, FLAC, WAV)

### 2. Aplicar calificaciones masivas

```bash
python main.py
# Opción 2: Aplicar calificación
# Carpeta: D:\Music\01-Base de datos
# Rating: 4 (aplicará 4★ a todos)
```

### 3. Verificar cambios

```bash
python main.py
# Opción 1: Escanear (verifica que se aplicó)
```

### 4. Exportar y llevar a Linux

```bash
# Windows: copia la carpeta D:\Music\01-Base de datos
# Linux: abre en Strawberry Player
```

---

## 📊 Uso Detallado de Scripts

### `main.py` - Interfaz Principal

**Recomendado para usuarios normales**

```bash
python main.py
```

Menú interactivo con todas las funciones.

---

### `migrate_ratings.py` - Escaneo y Reportes

**Ver estadísticas de calificaciones:**

```bash
python migrate_ratings.py scan "D:\Music\01-Base de datos"
```

**Generar reporte JSON detallado:**

```bash
python migrate_ratings.py scan "D:\Music\01-Base de datos" export
```

**Output típico:**
```
✓ Total de archivos: 212
✓ Con calificación: 5
✓ Sin calificación: 207

📀 Por formato:
   • FLAC: 207
   • MP3: 5

⭐ Distribución de calificaciones:
   1★:   1 
   3★:   4
```

---

### `apply_ratings.py` - Aplicar Masivamente

**Aplicar 4★ a todos los archivos de una carpeta:**

```bash
python apply_ratings.py "D:\Music\01-Base de datos" 4
```

**Aplicar 5★ a una subcarpeta:**

```bash
python apply_ratings.py "D:\Music\01-Base de datos\2020 - Power Up" 5
```

---

### `manage_ratings.py` - Gestión Manual

**Leer/modificar calificación de UN archivo:**

```bash
python manage_ratings.py
```

Interfaz interactiva para:
1. Ver calificación actual
2. Asignar nueva calificación (0-5)
3. Salir

---

### `batch_ratings.py` - Procesamiento por Lotes

**Listar todas las calificaciones:**

```bash
python batch_ratings.py list "D:\Music\01-Base de datos"
```

**Exportar a JSON:**

```bash
python batch_ratings.py export "D:\Music\01-Base de datos" ratings.json
```

**Importar desde JSON:**

```bash
python batch_ratings.py import ratings.json
```

---

## ⭐ Escala de Calificaciones

| Valor | Significado | Uso |
|-------|------------|-----|
| 0 | Sin calificar | Archivos no revisados |
| 1 | Malo | No me gusta |
| 2 | Regular | Aceptable |
| 3 | Bueno | Me gusta |
| 4 | Muy bueno | Me gusta mucho |
| 5 | Excelente | Favorito ❤️ |

---

## 🎯 Flujo de Migración Completo

### En Windows (ahora mismo)

```bash
# 1. Escanear biblioteca
python main.py
# Opción 1

# 2. Revisar reporte (ver qué está sin calificar)
# ratings_report.json

# 3. Aplicar calificaciones masivas (o manualmente con Strawberry en Linux)
python main.py
# Opción 2

# 4. Verificar cambios
python main.py
# Opción 1 (repite el escaneo)
```

### En Linux (después de copiar archivos)

```bash
# 1. Copia la carpeta D:\Music\01-Base de datos a /home/user/Music/
# 2. Abre Strawberry Player
# 3. Añade la carpeta a la biblioteca
# 4. Las calificaciones aparecerán automáticamente
#    (las leyó de los metadatos POPM/RATING)
```

---

## 📁 Formatos Soportados

### MP3
- **Etiqueta:** ID3v2 POPM (Popular Meter)
- **Rango:** 0-255 (convertido a 0-5)
- **Compatible con:** iTunes, Windows Media Player, Strawberry, foobar2000

### FLAC
- **Etiqueta:** Vorbis Comment `RATING`
- **Rango:** 0-5 (estándar)
- **Compatible con:** Strawberry, foobar2000, MediaMonkey

### WAV
- **Etiqueta:** Metadata block `RATING`
- **Rango:** 0-5
- **Nota:** Menos común, pero funciona en Strawberry

---

## 🔍 Solución de Problemas

### P: "No se encuentran los archivos"
**R:** Verifica que la ruta sea correcta:
```bash
# Opción 1: Ruta relativa (si AC-DC está en el mismo folder)
python apply_ratings.py AC-DC 4

# Opción 2: Ruta absoluta
python apply_ratings.py "D:\Music\01-Base de datos" 4
```

### P: "ModuleNotFoundError: No module named 'mutagen'"
**R:** Instala la dependencia:
```bash
pip install mutagen
```
*(Los scripts lo hacen automáticamente)*

### P: "Los cambios no se ven en Strawberry"
**R:** 
1. Asegúrate de haber copiado los archivos DESPUÉS de aplicar calificaciones
2. En Strawberry: menú → Rescannear biblioteca
3. Reinicia Strawberry

### P: "Quiero revertir cambios"
**R:** No hay revertir directo, pero puedes:
1. Guardar un backup antes
2. Aplicar calificación 0 a todos: `python apply_ratings.py folder 0`

---

## 📊 Ejemplo de Reporte Generado

```json
{
  "timestamp": "2026-01-19T10:30:45.123456",
  "folder": "D:\\Music\\01-Base de datos",
  "statistics": {
    "total": 212,
    "with_rating": 5,
    "without_rating": 207,
    "by_rating": {
      "1": 1,
      "3": 4
    },
    "by_format": {
      "FLAC": 207,
      "MP3": 5
    },
    "errors_count": 0
  },
  "files": [
    {
      "file": "01 - Song Name.flac",
      "path": "...",
      "rating": 4,
      "format": "FLAC",
      "relative_path": "2020 - Power Up/01 - Song Name.flac"
    }
  ]
}
```

---

## 🔐 Notas de Seguridad

- ✅ Los scripts NO eliminan archivos
- ✅ Solo modifican metadatos (no el contenido de audio)
- ✅ Se recomienda hacer backup antes de aplicar cambios masivos
- ✅ Compatible con Windows Media Player (no interfiere)

---

## 💡 Tips

1. **Antes de aplicar cambios masivos:**
   ```bash
   python migrate_ratings.py scan "carpeta" export
   # Revisa el JSON generado
   ```

2. **Para archivos específicos:**
   ```bash
   python manage_ratings.py
   # Interfaz manual para un archivo a la vez
   ```

3. **Para migración desde WMP:**
   - Exporta tu biblioteca desde WMP (XML o M3U)
   - Usa ese archivo como referencia
   - Aplicar calificaciones manualmente o por lotes

---

## 📞 Soporte

Si hay problemas:
1. Verifica la ruta de la carpeta
2. Asegúrate que los archivos no estén en uso
3. Intenta con un archivo de prueba primero
4. Revisa los logs (si los hay)

---

## 🎉 ¡Listo!

Ahora puedes:
- ✅ Migrar calificaciones WMP a Strawberry
- ✅ Gestionar calificaciones masivamente
- ✅ Verificar estado con reportes
- ✅ Exportar/importar calificaciones

**¡A disfrutar tu música en Strawberry Player con las calificaciones de WMP!** 🎵

---

*Última actualización: 19/01/2026*
*Compatible con: Windows 7+, Linux (Strawberry Player)*
