import os
import shutil
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    filename='file_organizer.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Define file type categories
FILE_CATEGORIES = {
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    "Videos": ['.mp4', '.avi', '.mov', '.mkv'],
    "Documents": ['.pdf', '.docx', '.doc', '.txt', '.xls', '.xlsx', '.pptx'],
    "Music": ['.mp3', '.wav', '.aac'],
    "Archives": ['.zip', '.rar', '.tar', '.gz'],
    "Scripts": ['.py', '.js', '.html', '.css'],
}

# Fallback category
DEFAULT_CATEGORY = "Others"

def get_category(file_name):
    """Return category for the given file based on its extension."""
    ext = os.path.splitext(file_name)[1].lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return DEFAULT_CATEGORY

def organize_files(source_folder):
    """Organizes files in the given folder into categorized subfolders."""
    if not os.path.exists(source_folder):
        print("The provided folder does not exist.")
        return

    files = os.listdir(source_folder)

    for file in files:
        source_path = os.path.join(source_folder, file)

        # Skip directories and hidden/system files
        if os.path.isdir(source_path) or file.startswith('.'):
            continue

        category = get_category(file)
        target_folder = os.path.join(source_folder, category)

        # Create target folder if it doesn’t exist
        os.makedirs(target_folder, exist_ok=True)

        # Destination path
        target_path = os.path.join(target_folder, file)

        # Avoid overwriting
        if os.path.exists(target_path):
            base, ext = os.path.splitext(file)
            file = f"{base}_{datetime.now().strftime('%Y%m%d%H%M%S')}{ext}"
            target_path = os.path.join(target_folder, file)

        # Move the file
        shutil.move(source_path, target_path)

        print(f"Moved: {file} --> {category}/")
        logging.info(f"Moved: {file} --> {category}/")

if __name__ == "__main__":
    folder_path = input("Enter the full path of the folder to organize: ").strip()
    organize_files(folder_path)
    print("✅ File organization completed.")
