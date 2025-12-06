# File Organizer 🗂️

**"I hate manually sorting my Downloads folder, so I built this."**

A Python script that automatically organizes your messy directories by sorting files into categorized folders based on their type.

## Features

✨ **Smart Categorization** - Automatically sorts files into 7 categories:
- Images (jpg, png, gif, etc.)
- Documents (pdf, docx, xlsx, etc.)
- Videos (mp4, mkv, mov, etc.)
- Audio (mp3, wav, flac, etc.)
- Archives (zip, rar, 7z, etc.)
- Code (py, js, html, etc.)
- Executables (exe, dmg, deb, etc.)

🔒 **Safe Operation** - Dry run mode to preview changes before moving files

📅 **Date Organization** - Optional date-based subfolders (YYYY-MM)

🎯 **Duplicate Handling** - Automatically renames files if duplicates exist

📊 **Detailed Summary** - Shows exactly what was organized

## Quick Start

```bash
# Preview what would happen (recommended first step)
python file_organizer.py ~/Downloads --dry-run

# Actually organize the files
python file_organizer.py ~/Downloads

# Organize your Desktop
python file_organizer.py ~/Desktop

# Organize with date-based subfolders
python file_organizer.py ~/Downloads --date-folders
```

## Usage

```bash
python file_organizer.py [directory] [options]
```

### Arguments

- `directory` - Path to organize (default: ~/Downloads)
- `--dry-run` - Preview changes without moving files
- `--date-folders` - Create YYYY-MM subfolders within categories

## Example Output

```
🔍 Scanning: /home/user/Downloads
📦 Organizing files...

✓ vacation.jpg → Images/
✓ report.pdf → Documents/
✓ song.mp3 → Audio/
✓ movie.mp4 → Videos/
✓ archive.zip → Archives/

============================================================
📊 ORGANIZATION SUMMARY
============================================================

Total files organized: 5

  Images          :   1 files
  Documents       :   1 files
  Audio           :   1 files
  Videos          :   1 files
  Archives        :   1 files

✅ All files organized in: /home/user/Downloads
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Tips

1. **Always run with `--dry-run` first** to see what will happen
2. The script only organizes files in the top level of the directory (doesn't touch subdirectories)
3. Existing organized folders won't be moved
4. Files with duplicate names get a number suffix (e.g., `file_1.pdf`)

## Customization

Edit the `FILE_CATEGORIES` dictionary in the script to add your own categories or file extensions:

```python
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', ...],
    'Documents': ['.pdf', '.doc', ...],
    # Add your own categories here
}
```

## License

Free to use and modify as you wish!
