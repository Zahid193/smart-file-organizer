import os
import shutil
import argparse
from datetime import datetime

FILE_TYPES = {
    "Images": ["jpg", "jpeg", "png"],
    "Documents": ["pdf", "docx", "txt"],
    "Videos": ["mp4", "mkv"],
    "Audio": ["mp3", "wav"]
}

def log_action(message):
    with open("organizer.log", "a") as log:
        log.write(f"{datetime.now()} - {message}\n")

def organize_folder(folder_path, dry_run=False):
    if not os.path.isdir(folder_path):
        print("Invalid folder path!")
        return

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path):
            continue

        if "." not in file:
            continue

        ext = file.split(".")[-1].lower()
        moved = False

        for folder, extensions in FILE_TYPES.items():
            if ext in extensions:
                target_folder = os.path.join(folder_path, folder)

                if dry_run:
                    print(f"[DRY RUN] {file} → {folder}")
                    log_action(f"DRY RUN: {file} → {folder}")
                else:
                    os.makedirs(target_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_folder, file))
                    print(f"Moved: {file} → {folder}")
                    log_action(f"Moved: {file} → {folder}")

                moved = True
                break

        if not moved:
            other_folder = os.path.join(folder_path, "Others")

            if dry_run:
                print(f"[DRY RUN] {file} → Others")
                log_action(f"DRY RUN: {file} → Others")
            else:
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, file))
                print(f"Moved: {file} → Others")
                log_action(f"Moved: {file} → Others")

def main():
    parser = argparse.ArgumentParser(description="Smart File Organizer")

    parser.add_argument("path", help="Folder path to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")

    args = parser.parse_args()

    organize_folder(args.path, args.dry_run)

if __name__ == "__main__":
    main()