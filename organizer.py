import os
import shutil
import sys
from pathlib import Path

# File type mapping
EXTENSION_MAP = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Docs": [".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".txt"],
    "Zips": [".zip", ".rar", ".7z"],
    "Code": [".py", ".cpp", ".c", ".java", ".js", ".html", ".css"],
}

def get_category(extension: str):
    extension = extension.lower()
    for category, exts in EXTENSION_MAP.items():
        if extension in exts:
            return category
    return None

def organize_folder(folder_path: Path):
    if not folder_path.exists() or not folder_path.is_dir():
        print(f"Path does not exist or is not a folder: {folder_path}")
        return

    moved_count = {}
    total_files = 0

    for item in folder_path.iterdir():
        if item.is_file():
            total_files += 1
            ext = item.suffix
            category = get_category(ext)

            if not category:
                # Skip unknown file types
                continue

            target_dir = folder_path / category
            target_dir.mkdir(exist_ok=True)

            target_path = target_dir / item.name

            # Avoid overwriting files
            if target_path.exists():
                stem = item.stem
                counter = 1
                while True:
                    new_name = f"{stem}_{counter}{item.suffix}"
                    new_target = target_dir / new_name
                    if not new_target.exists():
                        target_path = new_target
                        break
                    counter += 1

            shutil.move(str(item), str(target_path))
            moved_count[category] = moved_count.get(category, 0) + 1

    print("\n✅ Organizing complete!")
    print(f"Total files scanned: {total_files}")
    if not moved_count:
        print("No files were moved (maybe everything is already organized or unknown types).")
    else:
        print("Files moved by category:")
        for cat, count in moved_count.items():
            print(f"  - {cat}: {count}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        folder = Path(sys.argv[1])
    else:
        folder = Path.home() / "Downloads"  # default

    print(f"📂 Organizing folder: {folder}")
    organize_folder(folder)
