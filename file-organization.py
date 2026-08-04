import os 
import shutil 

folder_path = "/home/zenith/Downloads/file_organizer"

file_type = { "Images": [".png", ".svg", ".webp", ".jpg", ".jpeg"], "Video": [".mp4", ".mkv", ".mov", ".avi"], "File": [".pdf", ".docx", ".txt"], "Arsip": [".zip", ".rar"]}

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    if os.path.isdir(file_path):
        continue 

ext = os.path.splitext(filename)[1].lower()
for folder, extensions in file_type.items():
    if ext in extensions:
        target_folder = os.path.join(folder_path, folder)
        os.makedirs(target_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(target_folder, filename))
        break



