# 🚀 Guía: Subir a GitHub

## 📋 Resumen

Tu repositorio Git local ya está creado con todos los archivos. Ahora necesitas:

1. Crear un repositorio en GitHub
2. Conectar tu local con GitHub
3. Subir el código

**Tiempo estimado: 5 minutos**

---

## ✅ Verificar el estado del repositorio

Antes de subir, verifica que todo está listo:

```bash
cd "c:\Users\ROG\OneDrive\Documents\WMP tags"
git status
```

**Resultado esperado:**
```
On branch master
nothing to commit, working tree clean
```

---

## 📝 Paso 1: Crear el repositorio en GitHub

### En tu navegador:

1. Ve a: https://github.com/new
2. Ingresa estos datos:

   | Campo | Valor |
   |-------|-------|
   | Repository name | `wmp-rating-migrator` |
   | Description | `Migrate music ratings from WMP to Strawberry Player` |
   | Visibility | `Public` (si quieres compartir) o `Private` |

3. **NO** marques "Initialize this repository with:"
4. Click: **Create repository**

### Resultado:
Verás una página con comandos. La URL será:
```
https://github.com/TU_USUARIO/wmp-rating-migrator
```

---

## 🔗 Paso 2: Conectar tu repositorio local

Tu carpeta local ya tiene un repositorio Git inicializado. Ahora necesitas vincular con GitHub.

### Opción A: Script Automatizado (Recomendado)

**Windows:**
```bash
setup_github.bat
```

**Linux/Mac:**
```bash
bash setup_github.sh
```

El script te pedirá:
- Tu usuario de GitHub
- El nombre del repositorio

Y se encargará del resto.

---

### Opción B: Manual (Paso a Paso)

1. **Agregar el remoto:**
   ```bash
   cd "c:\Users\ROG\OneDrive\Documents\WMP tags"
   git remote add origin https://github.com/TU_USUARIO/wmp-rating-migrator.git
   ```

   Reemplaza:
   - `TU_USUARIO` = tu usuario en GitHub
   - `wmp-rating-migrator` = nombre del repositorio

2. **Cambiar rama a 'main':**
   ```bash
   git branch -M main
   ```

3. **Subir el código:**
   ```bash
   git push -u origin main
   ```

4. **Se te pedirá autenticación:**
   - Usuario: tu usuario de GitHub
   - Contraseña: tu contraseña o token

---

## 🔑 Tipos de Autenticación

### Opción 1: Usuario + Contraseña
La más simple, pero solo funciona si no tienes 2FA.

### Opción 2: Personal Access Token (Recomendado)
Si tienes 2FA o quieres mayor seguridad:

1. Ve a: https://github.com/settings/tokens
2. Click: **Generate new token**
3. Nombre: `WMP-Rating-Migrator`
4. Selecciona: `repo` (acceso completo a repositorios)
5. Click: **Generate token**
6. Copia el token
7. Usa como "contraseña" cuando Git lo pida

---

## ✅ Verificar que está subido

Después del `git push`:

```bash
git remote -v
```

Deberías ver:
```
origin  https://github.com/TU_USUARIO/wmp-rating-migrator.git (fetch)
origin  https://github.com/TU_USUARIO/wmp-rating-migrator.git (push)
```

Visita tu repositorio en:
```
https://github.com/TU_USUARIO/wmp-rating-migrator
```

---

## 📊 Lo que se sube

✅ Archivos subidos:
- `main.py`
- `migrate_ratings.py`
- `apply_ratings.py`
- `manage_ratings.py`
- `batch_ratings.py`
- `tutorial.py`
- `START.bat`
- Toda la documentación (README.md, etc.)
- `ejemplo_calificaciones.json`
- `.gitignore`

❌ Archivos excluidos (por .gitignore):
- `AC-DC/` (carpeta de prueba)
- `*.mp3`, `*.wav`, `*.flac` (archivos de audio)
- `__pycache__/` (caché de Python)
- `ratings*.json` (reportes generados)

---

## 🎯 Después de subir

### 1. Personalizar el repositorio

En GitHub, en la página de tu repositorio:

- **Edita la descripción:**
  Settings → About → Edit

- **Agrega un LICENSE** (opcional):
  Add file → Create new file → nombre: `LICENSE` → Selecciona una licencia

- **Activa los temas:**
  Settings → Topics → Agrega tags relevantes:
  - `python`
  - `audio`
  - `music-player`
  - `strawberry-player`
  - `metadata`

### 2. Configura GitHub Pages (opcional)

Si quieres un sitio web:
- Settings → Pages → Source: main → Folder: /docs

### 3. Protege la rama (opcional)

- Settings → Branches → Add rule
  - Branch name: `main`
  - Require pull request reviews

---

## 📝 Comandos para Futuras Actualizaciones

Una vez conectado, actualizar es fácil:

```bash
# Ver cambios
git status

# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción del cambio"

# Subir
git push
```

### Ejemplo:
```bash
cd "c:\Users\ROG\OneDrive\Documents\WMP tags"
git add .
git commit -m "Fix: improve rating detection for FLAC files"
git push
```

---

## 🆘 Problemas Comunes

### Error: "fatal: remote origin already exists"
Ya conectaste una vez. Usa:
```bash
git remote set-url origin https://github.com/TU_USUARIO/wmp-rating-migrator.git
```

### Error: "fatal: 'origin' does not appear to be a 'git' repository"
El remoto no está conectado. Usa:
```bash
git remote add origin https://github.com/TU_USUARIO/wmp-rating-migrator.git
```

### Error: "authentication failed"
Credenciales incorrectas o token expirado. Verifica:
- Usuario correcto
- Contraseña/token correcto
- Token no expirado

### Error: "refused to merge"
Generalmente porque el repositorio de GitHub tiene archivos que tu local no. Usa:
```bash
git pull origin main
```

---

## 📊 Estado Actual

✅ Repositorio Git local inicializado
✅ 17 archivos en Git (sin pruebas)
✅ 1 commit: "Initial commit"
✅ Listo para conectar con GitHub

Próximo paso: Ejecutar `setup_github.bat` (Windows) o `setup_github.sh` (Linux)

---

## 💡 Tips

1. **Haz commits regularmente:**
   ```bash
   git commit -m "Descripción clara del cambio"
   ```

2. **Escribe buenos mensajes de commit:**
   - Usa verbo en imperativo: "Add", "Fix", "Improve"
   - Primera línea: ~50 caracteres
   - Detalles en siguiente párrafo

3. **Ejemplo de buen mensaje:**
   ```
   Add batch processing for FLAC ratings
   
   Implement new features:
   - Process multiple FLAC files simultaneously
   - Add progress bar for user feedback
   - Optimize memory usage
   ```

4. **Crea ramas para nuevas features:**
   ```bash
   git checkout -b feature/new-format-support
   # hacer cambios
   git commit -m "Add support for OGG format"
   git push origin feature/new-format-support
   # Luego crear Pull Request en GitHub
   ```

---

## 📚 Recursos

- Git Docs: https://git-scm.com/doc
- GitHub Help: https://docs.github.com/
- GitHub Desktop (GUI): https://desktop.github.com/

---

**¡Listo para compartir tu proyecto con el mundo!** 🌍

