#!/bin/bash
# Demo script to test the file organizer

echo "🎬 File Organizer Demo"
echo "====================="
echo ""

# Create a test directory with sample files
TEST_DIR="./test_messy_folder"
mkdir -p "$TEST_DIR"

echo "📁 Creating messy test folder with sample files..."
cd "$TEST_DIR"

# Create sample files
touch "vacation_photo.jpg"
touch "report_2024.pdf"
touch "presentation.pptx"
touch "favorite_song.mp3"
touch "movie_clip.mp4"
touch "backup.zip"
touch "script.py"
touch "notes.txt"
touch "spreadsheet.xlsx"
touch "image2.png"

cd ..

echo "✅ Created 10 sample files in $TEST_DIR"
echo ""
echo "📋 Files before organization:"
ls -1 "$TEST_DIR"
echo ""

# Run dry-run first
echo "🔍 Running DRY RUN to preview changes..."
echo ""
python file_organizer.py "$TEST_DIR" --dry-run

echo ""
echo "Press Enter to actually organize the files..."
read

# Actually organize
python file_organizer.py "$TEST_DIR"

echo ""
echo "📂 Directory structure after organization:"
tree "$TEST_DIR" 2>/dev/null || find "$TEST_DIR" -type f

echo ""
echo "🧹 To clean up the test folder, run: rm -rf $TEST_DIR"
