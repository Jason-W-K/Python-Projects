import os
import shutil

SOURCE = "test_files"

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Code": [".py", ".html", ".css", ".js"],

}

def organize_files():
    if not os.path.exists(SOURCE):
        print("Source folder does not exist!")
        return

    moved = 0

    for filename in os.listdir(SOURCE):
        file_path = os.path.join(SOURCE, filename)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(filename)[1].lower()
        category = "Others"

        for folder, extensions in CATEGORIES.items():
            if extension in extensions:
                category = folder
                break

        destination = os.path.join(SOURCE, category)
        os.makedirs(destination, exist_ok=True)

        target = os.path.join(destination, filename)

        if os.path.exists(target):
            print("Skipped duplicate:", filename)
            continue

        shutil.move(file_path, target)
        moved += 1
        print("Moved:", filename, "->", category)

    print("\nOrganization complete!")
    print("Files moved:", moved)


organize_files()