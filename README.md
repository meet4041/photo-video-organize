# Image & Video Organizer

A Python script that automatically organizes images and videos from an input folder into separate categorized folders.

## Features

- **Automatic Organization**: Scans the input folder and copies files to Photo or Video folders
- **Preserves Originals**: Original files remain in the input folder
- **Duplicate Prevention**: Automatically renames files if duplicates exist
- **Supported Formats**:
  - **Images**: jpg, jpeg, png, bmp, webp, gif
  - **Videos**: mp4, mov, avi, mkv, wmv, flv

## Folder Structure

```
Img-Video/
  ├── input/          # Place your images and videos here
  ├── Photo/          # Organized photos (created automatically)
  ├── Video/          # Organized videos (created automatically)
  ├── script.py       # Main script
  └── README.md       # This file
```

## How to Use

1. **Add your files** to the `input` folder
2. **Run the script**:
   ```bash
   python script.py
   ```
3. **Check the results**:
   - Photos are copied to the `Photo` folder
   - Videos are copied to the `Video` folder
   - Originals remain in the `input` folder

## Output Example

```
Smart Media Organizer Started

[IMAGE COPIED] photo1.jpg
[VIDEO COPIED] video1.mp4
[IMAGE COPIED] picture.png

====================================
Organization Completed
====================================
Photos Copied : 2
Videos Copied : 1
Skipped Files: 0
====================================
```

## Notes

- Unsupported file types are skipped
- If a file with the same name exists, it gets renamed with a counter (file_1, file_2, etc.)
- Original files are never deleted
