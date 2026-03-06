
import os
import shutil

# Folder to organize (change if needed)
TARGET_DIR = "sample_folder"

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Code": [".py", ".html", ".css", ".js"],
    "Data": [".csv", ".json", ".xlsx"]
}

def organize_files(directory):
    if not os.path.exists(directory):
        print("Directory does not exist.")
        return

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        if os.path.isdir(file_path):
            continue

        moved = False

        for folder, extensions in FILE_TYPES.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                target_folder = os.path.join(directory, folder)
                os.makedirs(target_folder, exist_ok=True)

                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Moved {filename} -> {folder}")
                moved = True
                break

        if not moved:
            other = os.path.join(directory, "Other")
            os.makedirs(other, exist_ok=True)
            shutil.move(file_path, os.path.join(other, filename))

if __name__ == "__main__":
    organize_files(TARGET_DIR)
