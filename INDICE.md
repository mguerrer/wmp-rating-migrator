# 📑 ÍNDICE Y GUÍA DE ARCHIVOS

## 🎯 Por dónde empezar

**Primera vez?** → Comienza con uno de estos:

1. **Windows**: `START.bat` (double-click)
2. **Python**: `python main.py`
3. **Tutorial**: `python tutorial.py`

---

## 📂 Estructura de Archivos

```
WMP tags/
├─ 📄 INICIO.txt                 ← LEER PRIMERO (este archivo)
├─ 📄 PROYECTO_COMPLETADO.txt    ← Resumen del proyecto
├─ 📚 README.md                  ← Manual completo
├─ ⚡ REFERENCIA_RAPIDA.md       ← Comandos cortos
├─ 🎯 ESTRUCTURA.md              ← Visión general técnica
│
├─ 🖥️  SCRIPTS PRINCIPALES:
│  ├─ 🎮 main.py                 ← INTERFAZ PRINCIPAL (usa esto)
│  ├─ 📊 migrate_ratings.py      ← Escanear y reportes
│  ├─ ⭐ apply_ratings.py         ← Aplicar calificaciones
│  ├─ 🔧 manage_ratings.py       ← Editar individual
│  └─ 📦 batch_ratings.py        ← Lotes

├─ 🪟 WINDOWS:
│  └─ START.bat                  ← Menú para Windows

├─ 📖 TUTORIALES:
│  └─ tutorial.py                ← Guía paso a paso

├─ 📝 DATOS:
│  ├─ 03 A View to a Kill.mp3    ← Archivo MP3 de prueba
│  ├─ ejemplo_calificaciones.json ← Formato JSON
│  └─ AC-DC/                     ← Carpeta de prueba (212 archivos)

└─ (Este directorio)
```

---

## 🎯 Guía Rápida por Objetivo

### Objetivo: "Quiero ver mis archivos"
```bash
python migrate_ratings.py scan "D:\Music"
```
→ Ve [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)

### Objetivo: "Quiero aplicar calificaciones"
```bash
python apply_ratings.py "D:\Music" 4
```
→ Ve [README.md](README.md) - Sección "Aplicar Masivamente"

### Objetivo: "Quiero saber cómo funciona"
```bash
python tutorial.py
```
→ O lee [ESTRUCTURA.md](ESTRUCTURA.md)

### Objetivo: "Necesito ayuda"
```bash
cat REFERENCIA_RAPIDA.md
```
→ Ve la sección "Problemas Comunes"

### Objetivo: "Quiero entender todo"
```bash
python main.py
```
→ Menú interactivo con toda la documentación

---

## 📊 Archivo → Descripción

| Archivo | Tipo | Propósito | Usa si... |
|---------|------|----------|-----------|
| `main.py` | Python | Interfaz interactiva | Quieres un menú visual |
| `migrate_ratings.py` | Python | Escaneo/reportes | Necesitas estadísticas |
| `apply_ratings.py` | Python | Aplicación masiva | Quieres modificar archivos |
| `manage_ratings.py` | Python | Gestión individual | Editas 1-2 archivos |
| `batch_ratings.py` | Python | Procesamiento por lotes | Necesitas exportar/importar |
| `tutorial.py` | Python | Tutorial guiado | Es tu primer uso |
| `START.bat` | Windows | Menú ejecutable | Eres en Windows |
| `README.md` | Markdown | Manual completo | Necesitas documentación |
| `REFERENCIA_RAPIDA.md` | Markdown | Comandos cortos | Quieres referencia rápida |
| `ESTRUCTURA.md` | Markdown | Visión general | Quieres entender el proyecto |
| `PROYECTO_COMPLETADO.txt` | Text | Resumen | Quieres ver qué se hizo |
| `INICIO.txt` | Text | Inicio visual | Prefieres lectura visual |
| `ejemplo_calificaciones.json` | JSON | Datos de ejemplo | Necesitas formato de datos |
| `AC-DC/` | Folder | Datos de prueba | Quieres probar con 212 archivos |
| `03 A View to a Kill.mp3` | Audio | Archivo de prueba | Quieres probar individual |

---

## 🔄 Flujo de Uso Recomendado

```
┌─────────────┐
│  Comienza   │
└──────┬──────┘
       │
       ▼
┌──────────────────────┐
│  1. Leer INICIO.txt  │ ← VOS ESTÁS AQUÍ
└──────┬───────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  2. Ejecutar: python main.py     │
│     O: double-click START.bat    │
└──────┬───────────────────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  3. Opción 1: Escanear Carpeta   │
│     Ver qué tienes               │
└──────┬───────────────────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  4. Revisar Reporte              │
│     Leer README.md si necesitas  │
└──────┬───────────────────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  5. Opción 2: Aplicar             │
│     Calibrar calificaciones       │
└──────┬───────────────────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  6. Opción 1: Verificar           │
│     Confirmar cambios             │
└──────┬───────────────────────────┘
       │
       ▼
┌──────────────────────────────────┐
│  7. Copiar a Linux                │
│     Y disfrutar en Strawberry     │
└──────────────────────────────────┘
```

---

## 🎓 Aprende Según tu Experiencia

### 👶 Principiante
1. Lee: [INICIO.txt](INICIO.txt) (este archivo)
2. Ejecuta: `python main.py`
3. Lee: [README.md](README.md) - Primeras 50 líneas
4. Sigue el tutorial: `python tutorial.py`

### 👤 Usuario Normal
1. Lee: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)
2. Ejecuta: `python main.py`
3. Sigue: Escaneo → Aplicar → Verificar
4. Consulta: FAQ en README.md si hay dudas

### 👨‍💻 Desarrollador/Avanzado
1. Lee: [ESTRUCTURA.md](ESTRUCTURA.md)
2. Revisa: Código fuente de los scripts
3. Experimenta: `python -c "from mutagen.mp3 import MP3"`
4. Personaliza: Modifica los scripts según necesites

---

## 🚀 Comandos Más Usados

```bash
# Escanear
python migrate_ratings.py scan "D:\Music"

# Aplicar
python apply_ratings.py "D:\Music" 4

# Tutorial
python tutorial.py

# Interfaz
python main.py

# Individual
python manage_ratings.py
```

Más comandos en: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)

---

## 📞 Necesitas Ayuda?

### "¿No sé qué hacer?"
→ Ejecuta: `python tutorial.py`

### "¿Quiero referencia rápida?"
→ Lee: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)

### "¿Tengo un problema?"
→ Busca en: [README.md](README.md) - Sección FAQ

### "¿Quiero documentación completa?"
→ Lee: [README.md](README.md) - Todo el documento

### "¿Quiero entender la arquitectura?"
→ Lee: [ESTRUCTURA.md](ESTRUCTURA.md)

### "¿Necesito saber qué se hizo?"
→ Lee: [PROYECTO_COMPLETADO.txt](PROYECTO_COMPLETADO.txt)

---

## ✅ Checklist Rápido

- [ ] Python 3.6+ instalado
- [ ] Estoy en la carpeta correcta (C:\Users\ROG\OneDrive\Documents\WMP tags)
- [ ] He leído [INICIO.txt](INICIO.txt) (este archivo)
- [ ] He ejecutado: `python main.py` (Opción 1)
- [ ] Vi el reporte de escaneo
- [ ] Decidí qué calificación aplicar
- [ ] Ejecuté: `python main.py` (Opción 2)
- [ ] Verifiqué cambios: `python main.py` (Opción 1)
- [ ] Estoy listo para migrar a Linux

---

## 🎉 ¡Listo!

Has llegado al final de este índice. Ahora:

1. **Elige tu camino:**
   - Windows: `START.bat`
   - Python: `python main.py`
   - Tutorial: `python tutorial.py`

2. **O lee más:**
   - Manual: [README.md](README.md)
   - Referencia: [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)
   - Técnica: [ESTRUCTURA.md](ESTRUCTURA.md)

3. **¡Disfruta!**

```
    🎵 Migra tus calificaciones WMP a Strawberry 🎵
    ¡Y disfruta tu música en Linux con estilo!
```

---

*Índice de Archivos - 19 de enero de 2026*
*Proyecto: Migrador de Calificaciones WMP → Strawberry v1.0*
