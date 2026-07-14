from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cv2

from app.core.image.book_detector import BookDetector


SOURCE = Path("input/tests/books")
RESULT = Path("input/tests/detector")

RESULT.mkdir(
    parents=True,
    exist_ok=True,
)

detector = BookDetector()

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

    image = cv2.imread(str(file))

    if image is None:
        continue

    contour = detector.detect(image)

    preview = image.copy()

    if contour is not None:

        cv2.drawContours(
            preview,
            [contour],
            -1,
            (0, 255, 0),
            3,
        )

    cv2.imwrite(
        str(RESULT / (file.stem + ".jpg")),
        preview,
    )

print("Готово")