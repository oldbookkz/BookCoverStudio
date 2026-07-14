from pathlib import Path

import cv2

from app.core.image.book_cutout import BookCutout


SOURCE = Path("input/tests/books")
RESULT = Path("input/tests/results")

RESULT.mkdir(
    parents=True,
    exist_ok=True,
)

cutout = BookCutout()

count = 0

for file in sorted(SOURCE.glob("*")):

    if file.suffix.lower() not in (
        ".jpg",
        ".jpeg",
        ".png",
        ".tif",
        ".tiff",
    ):
        continue

    print(file.name)

    image = cv2.imread(
        str(file),
        cv2.IMREAD_COLOR,
    )

    if image is None:
        continue

    result = cutout.process(image)

    if result is None:
        continue

    out = RESULT / (file.stem + ".png")

    cv2.imwrite(
        str(out),
        result,
    )

    count += 1

print()
print("Готово:", count)