import os
import shutil

# Current folder will be organized
path = os.getcwd()

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"],
}

# Scan all files
for file in os.listdir(path):
    file_path = os.path.join(path, file)
    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get extension
    extension = os.path.splitext(file)[1].lower()

    moved = False

    # Match extension
    for folder, extensions in file_types.items():

        if extension in extensions:
            folder_path = os.path.join(path, folder)
            # Create folder if not exists
            os.makedirs(folder_path, exist_ok=True)
            # Move file
            shutil.move(file_path, os.path.join(folder_path, file))
            print(f"Moved {file} → {folder}")
            moved = True
            break

    # Uncategorized files
    if not moved:

        other_folder = os.path.join(path, "Others")
        os.makedirs(other_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(other_folder, file))
        print(f"Moved {file} → Others")

print("\nFiles organized successfully!")
