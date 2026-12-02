import shutil
import time
from pathlib import Path

FOLDERS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Spreadsheets": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"],
    "Archives": [".zip", ".rar"],
}

def organize(folder):
    start = time.time()
    moved = 0
    for item in Path(folder).iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for name, exts in FOLDERS.items():
                if ext in exts:
                    dest = Path(folder) / name
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest / item.name))
                    moved += 1
                    break
    print(f"Moved {moved} files in {time.time() - start:.2f} seconds")

organize(r"C:\Users\syeds\Desktop\test_folder")