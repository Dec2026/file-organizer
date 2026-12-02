import shutil
import time
from pathlib import Path

FOLDERS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Spreadsheets": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

def organize(folder):
    start = time.time()
    moved = 0
    for item in Path(folder).iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            target = "Others"
            for name, exts in FOLDERS.items():
                if ext in exts:
                    target = name
                    break
            dest = Path(folder) / target
            dest.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest / item.name))
            moved += 1
    print(f"Moved {moved} files in {time.time() - start:.2f} seconds")

organize(Path(__file__).parent / "test_folder")