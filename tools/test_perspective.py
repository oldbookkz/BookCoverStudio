from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import cv2
import numpy as np

from app.core.image.book_detector import BookDetector


SOURCE = Path("input/tests/books")
RESULT = Path("input/tests/perspective")

RESULT.mkdir(
    parents=True,
    exist_ok=True,
)

detector = BookDetector()


def order_points(points):

    pts = np.array(points, dtype=np.float32)

    s = pts.sum(axis=1)
    diff = np.diff(pts, axis=1).reshape(-1)

    ordered = np.zeros((4, 2), dtype=np.float32)

    ordered[0] = pts[np.argmin(s)]      # TL
    ordered[2] = pts[np.argmax(s)]      # BR
    ordered[1] = pts[np.argmin(diff)]   # TR
    ordered[3] = pts[np.argmax(diff)]   # BL

    return ordered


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

    if contour is None:
        continue

    pts = order_points(contour.reshape(4, 2))

    width_top = np.linalg.norm(pts[1] - pts[0])
    width_bottom = np.linalg.norm(pts[2] - pts[3])

    height_left = np.linalg.norm(pts[3] - pts[0])
    height_right = np.linalg.norm(pts[2] - pts[1])

    width = int(max(width_top, width_bottom))
    height = int(max(height_left, height_right))

    dst = np.array(
        [
            [0, 0],
            [width - 1, 0],
            [width - 1, height - 1],
            [0, height - 1],
        ],
        dtype=np.float32,
    )

    matrix = cv2.getPerspectiveTransform(
        pts,
        dst,
    )

    result = cv2.warpPerspective(
        image,
        matrix,
        (width, height),
    )

    cv2.imwrite(
        str(RESULT / file.name),
        result,
    )

print("Готово")