import os
import shutil
from pathlib import Path

# ============================================================
# INPUT FOLDER
# ============================================================

INPUT_FOLDER = "input"

# ============================================================
# OUTPUT FOLDERS
# ============================================================

IMAGE_FOLDER = "Photo"
VIDEO_FOLDER = "Video"

# ============================================================
# SUPPORTED EXTENSIONS
# ============================================================

IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
    ".gif"
]

VIDEO_EXTENSIONS = [
    ".mp4",
    ".mov",
    ".avi",
    ".mkv",
    ".wmv",
    ".flv"
]

# ============================================================
# CREATE OUTPUT FOLDERS
# ============================================================

os.makedirs(IMAGE_FOLDER, exist_ok=True)
os.makedirs(VIDEO_FOLDER, exist_ok=True)

# ============================================================
# SAFE COPY FUNCTION
# ============================================================

def copy_file(file_path, destination_folder):

    filename = os.path.basename(file_path)

    destination_path = os.path.join(destination_folder, filename)

    # Prevent overwrite if filename already exists
    counter = 1

    while os.path.exists(destination_path):

        name, ext = os.path.splitext(filename)

        new_filename = f"{name}_{counter}{ext}"

        destination_path = os.path.join(
            destination_folder,
            new_filename
        )

        counter += 1

    shutil.copy2(file_path, destination_path)

# ============================================================
# SCAN INPUT FOLDER
# ============================================================

all_files = list(Path(INPUT_FOLDER).glob("*"))

print("\n====================================")
print("Smart Media Organizer Started")
print("====================================\n")

image_count = 0
video_count = 0
skipped_count = 0

for file in all_files:

    # Skip folders
    if file.is_dir():
        continue

    extension = file.suffix.lower()

    # ========================================================
    # IMAGE FILES
    # ========================================================

    if extension in IMAGE_EXTENSIONS:

        copy_file(str(file), IMAGE_FOLDER)

        image_count += 1

        print(f"[IMAGE COPIED] {file.name}")

    # ========================================================
    # VIDEO FILES
    # ========================================================

    elif extension in VIDEO_EXTENSIONS:

        copy_file(str(file), VIDEO_FOLDER)

        video_count += 1

        print(f"[VIDEO COPIED] {file.name}")

    # ========================================================
    # UNSUPPORTED FILES
    # ========================================================

    else:

        skipped_count += 1

        print(f"[SKIPPED] {file.name}")

# ============================================================
# SUMMARY
# ============================================================

print("\n====================================")
print("Organization Completed")
print("====================================")
print(f"Photos Copied : {image_count}")
print(f"Videos Copied : {video_count}")
print(f"Skipped Files: {skipped_count}")
print("====================================\n")