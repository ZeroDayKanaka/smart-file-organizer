import os
import shutil

folder_path = input("Enter the folder path to organize: ")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac", ".flac"]
}

for folder in file_types.keys():
    folder_dir = os.path.join(folder_path, folder)
    if not os.path.exists(folder_dir):
        os.makedirs(folder_dir)

others_folder = os.path.join(folder_path, "Others")
if not os.path.exists(others_folder):
    os.makedirs(others_folder)

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isdir(file_path):
        continue

    _, extension = os.path.splitext(file)
    extension = extension.lower()

    moved = False

    for category, extensions in file_types.items():
        if extension in extensions:
            shutil.move(file_path, os.path.join(folder_path, category, file))
            moved = True
            break

    if not moved:
        shutil.move(file_path, os.path.join(others_folder, file))

print("✅ Files organized successfully!")