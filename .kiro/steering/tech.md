# Technical Stack

## Language & Runtime
- **Python 3.6+** (minimum version)
- Standard library only - no external dependencies

## Key Libraries Used
- `pathlib` - Modern file path handling
- `shutil` - File operations (moving files)
- `argparse` - CLI argument parsing
- `collections.defaultdict` - Statistics tracking
- `datetime` - Date-based folder organization

## Common Commands

### Running the Script
```bash
# Preview changes (always recommended first)
python file_organizer.py ~/Downloads --dry-run

# Organize files
python file_organizer.py ~/Downloads

# Organize with date subfolders
python file_organizer.py ~/Downloads --date-folders
```

### Testing
```bash
# Run the demo script to test functionality
bash demo.sh
```

### Making Executable
```bash
chmod +x file_organizer.py
./file_organizer.py ~/Downloads
```

## Build/Distribution
No build process required - single Python script that can be run directly or distributed as-is.
