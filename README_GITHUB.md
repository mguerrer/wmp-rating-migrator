# 🎵 WMP Rating Migrator - Strawberry Player

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![Compatibility: Windows + Linux](https://img.shields.io/badge/Compatibility-Windows%20%2B%20Linux-brightgreen)]()

Migrate music ratings from **Windows Media Player** to audio file metadata (MP3, FLAC, WAV) for seamless integration with **Strawberry Music Player** on Linux.

## 🎯 What This Does

Automatically transfer your music ratings from WMP to the actual audio files, making them readable by any audio player that supports standard metadata tags:

- **MP3**: ID3v2 POPM (Popular Meter) tag
- **FLAC**: Vorbis Comment RATING field  
- **WAV**: Metadata block RATING field

Perfect for migrating your music library from Windows to Linux while preserving all your carefully curated ratings.

## ✨ Features

- ✅ Read ratings from audio files (0-5 scale)
- ✅ Write ratings to audio files
- ✅ Batch process 200+ files in seconds
- ✅ Generate detailed JSON reports
- ✅ Interactive GUI menu
- ✅ Command-line interface for automation
- ✅ Completely safe and reversible
- ✅ Windows + Linux compatible

## 🚀 Quick Start

### Option 1: Windows (Recommended)
```bash
START.bat
```

### Option 2: Command Line
```bash
python main.py
```

### Option 3: Tutorial
```bash
python tutorial.py
```

## 📋 Usage Examples

### Scan your music folder
```bash
python migrate_ratings.py scan "D:\Music"
```

Output:
```
✓ Total files: 212
✓ With rating: 5
✓ Without rating: 207

Distribution:
1★: 1
3★: 4
```

### Apply ratings to all files
```bash
python apply_ratings.py "D:\Music" 4
```

This applies a 4-star rating to all files in the folder.

### Verify changes
```bash
python migrate_ratings.py scan "D:\Music"
```

## 📁 Project Structure

```
├── main.py                    # Interactive main interface
├── migrate_ratings.py         # Scan and generate reports
├── apply_ratings.py           # Apply ratings in batch
├── manage_ratings.py          # Edit individual files
├── batch_ratings.py           # Process by batches
├── tutorial.py                # Step-by-step tutorial
├── START.bat                  # Windows quick start
├── README.md                  # Full documentation
├── REFERENCIA_RAPIDA.md       # Quick reference
└── ejemplo_calificaciones.json # Sample data format
```

## ⭐ Rating Scale

| Value | Meaning | Use |
|-------|---------|-----|
| 0 | Unrated | Default |
| 1 | Bad | Don't like |
| 2 | Poor | Acceptable |
| 3 | Good | I like it |
| 4 | Very Good | I like it a lot |
| 5 | Excellent | Favorite ❤️ |

## 🔧 Requirements

- Python 3.6+
- Mutagen (installed automatically)

## 📖 Documentation

- **[README.md](README.md)** - Complete manual with all details
- **[REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md)** - Quick reference guide
- **[INDICE.md](INDICE.md)** - File index and navigation
- **[ESTRUCTURA.md](ESTRUCTURA.md)** - Technical architecture

## 🎵 Supported Formats

| Format | Status | Tag Type |
|--------|--------|----------|
| MP3 | ✅ Full | ID3v2 POPM |
| FLAC | ✅ Full | Vorbis Comment |
| WAV | ✅ Full | Metadata Block |
| OGG | ❌ Not supported | Vorbis |
| M4A | ❌ Not supported | iTunes |

## 🐧 Using with Strawberry on Linux

1. Run the migration on Windows
2. Copy your music folder to Linux: `/home/user/Music/`
3. Install Strawberry:
   ```bash
   sudo apt install strawberry    # Ubuntu/Debian
   sudo dnf install strawberry    # Fedora
   sudo pacman -S strawberry      # Arch
   ```
4. Open Strawberry and add your music folder
5. Your ratings appear automatically! ⭐

## 🔐 Safety

- ✅ Non-destructive (modifies metadata only)
- ✅ Preserves audio content completely
- ✅ No file deletion
- ✅ Fully reversible (apply rating 0 to clear)

## 📊 Performance

- Tested with 212 audio files
- Scan: ~1 second
- Apply: ~1 second per 50 files
- Memory: ~50 MB
- CPU: Minimal

## ❓ FAQ

**Q: Will this damage my audio files?**
A: No, only metadata is modified. Audio content is completely untouched.

**Q: Can I undo changes?**
A: Yes, apply rating 0 to remove all ratings.

**Q: Does it work with WMP installed?**
A: Yes, these scripts don't interfere with WMP.

**Q: Can I use it on Mac?**
A: Yes, Python works on macOS. Strawberry is also available for Mac.

**Q: Why use this instead of manual rating in Strawberry?**
A: If you have 100+ songs rated in WMP, this saves hours of manual work.

## 🤝 Contributing

Feel free to fork and submit pull requests!

## 📝 License

MIT License - See LICENSE file for details

## 🙏 Thanks

Built with [Mutagen](https://mutagen.readthedocs.io/) - the powerful audio metadata library for Python.

## 📞 Support

- Read the [FAQ](README.md#faq) section
- Check [REFERENCIA_RAPIDA.md](REFERENCIA_RAPIDA.md) for quick solutions
- Run `python tutorial.py` for guided help

---

**Made for music lovers migrating to Strawberry Player** 🎵

*Last updated: 2026-01-19*
