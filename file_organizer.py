#!/usr/bin/env python3
"""
File Organizer - "I hate manually sorting my Downloads folder, so I built this."

Automatically organizes files into categorized folders based on file extensions.
Handles duplicates, provides detailed logging, and keeps your directories clean.
"""

import os
import shutil
from pathlib import Path
from collections import defaultdict
from datetime import datetime
import argparse


# File type categories
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico', '.heic'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
    'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h', '.json', '.xml', '.yaml', '.yml', '.sh', '.sql'],
    'Executables': ['.exe', '.dmg', '.pkg', '.deb', '.rpm', '.appimage'],
    'Others': []  # Catch-all for unrecognized types
}


class FileOrganizer:
    def __init__(self, source_dir, dry_run=False, create_date_folders=False):
        self.source_dir = Path(source_dir).expanduser().resolve()
        self.dry_run = dry_run
        self.create_date_folders = create_date_folders
        self.stats = defaultdict(int)
        self.moved_files = []
        
    def get_category(self, file_path):
        """Determine the category of a file based on its extension."""
        ext = file_path.suffix.lower()
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                return category
        return 'Others'
    
    def get_unique_filename(self, dest_path):
        """Generate a unique filename if a file already exists."""
        if not dest_path.exists():
            return dest_path
        
        base = dest_path.stem
        ext = dest_path.suffix
        parent = dest_path.parent
        counter = 1
        
        while True:
            new_name = f"{base}_{counter}{ext}"
            new_path = parent / new_name
            if not new_path.exists():
                return new_path
            counter += 1
    
    def organize(self):
        """Main organization logic."""
        if not self.source_dir.exists():
            print(f"❌ Error: Directory '{self.source_dir}' does not exist.")
            return
        
        if not self.source_dir.is_dir():
            print(f"❌ Error: '{self.source_dir}' is not a directory.")
            return
        
        print(f"🔍 Scanning: {self.source_dir}")
        print(f"{'🔄 DRY RUN MODE - No files will be moved' if self.dry_run else '📦 Organizing files...'}\n")
        
        # Get all files in the source directory (not subdirectories)
        files = [f for f in self.source_dir.iterdir() if f.is_file()]
        
        if not files:
            print("✨ Directory is already clean! No files to organize.")
            return
        
        for file_path in files:
            try:
                category = self.get_category(file_path)
                
                # Create category folder
                if self.create_date_folders:
                    # Organize by date within categories
                    mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                    date_folder = mod_time.strftime("%Y-%m")
                    category_dir = self.source_dir / category / date_folder
                else:
                    category_dir = self.source_dir / category
                
                if not self.dry_run:
                    category_dir.mkdir(parents=True, exist_ok=True)
                
                # Determine destination path
                dest_path = category_dir / file_path.name
                dest_path = self.get_unique_filename(dest_path)
                
                # Move the file
                if not self.dry_run:
                    shutil.move(str(file_path), str(dest_path))
                
                self.stats[category] += 1
                self.moved_files.append((file_path.name, category, dest_path.relative_to(self.source_dir)))
                
                print(f"{'[DRY RUN] ' if self.dry_run else ''}✓ {file_path.name} → {category}/")
                
            except Exception as e:
                print(f"❌ Error moving {file_path.name}: {e}")
        
        self.print_summary()
    
    def print_summary(self):
        """Print organization summary."""
        print("\n" + "="*60)
        print("📊 ORGANIZATION SUMMARY")
        print("="*60)
        
        if not self.stats:
            print("No files were organized.")
            return
        
        total = sum(self.stats.values())
        print(f"\nTotal files organized: {total}\n")
        
        for category, count in sorted(self.stats.items(), key=lambda x: x[1], reverse=True):
            print(f"  {category:15} : {count:3} files")
        
        if self.dry_run:
            print("\n⚠️  This was a DRY RUN. Run without --dry-run to actually move files.")
        else:
            print(f"\n✅ All files organized in: {self.source_dir}")


def main():
    parser = argparse.ArgumentParser(
        description="Organize files into categorized folders automatically.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Organize Downloads folder (dry run first)
  python file_organizer.py ~/Downloads --dry-run
  
  # Actually organize the files
  python file_organizer.py ~/Downloads
  
  # Organize with date-based subfolders
  python file_organizer.py ~/Desktop --date-folders
        """
    )
    
    parser.add_argument(
        'directory',
        nargs='?',
        default='~/Downloads',
        help='Directory to organize (default: ~/Downloads)'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview changes without moving files'
    )
    
    parser.add_argument(
        '--date-folders',
        action='store_true',
        help='Create date-based subfolders (YYYY-MM) within categories'
    )
    
    args = parser.parse_args()
    
    organizer = FileOrganizer(
        args.directory,
        dry_run=args.dry_run,
        create_date_folders=args.date_folders
    )
    organizer.organize()


if __name__ == '__main__':
    main()
