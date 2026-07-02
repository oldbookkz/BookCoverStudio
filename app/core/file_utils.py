from pathlib import Path

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".tif",
    ".tiff",
    ".bmp",
    ".webp",
}


def find_images(folder: str):
    folder = Path(folder)

    if not folder.exists():
        return []

    files = []

    for file in folder.iterdir():
        if file.suffix.lower() in IMAGE_EXTENSIONS:
            files.append(file)

    files.sort()

    return files