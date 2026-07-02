import cv2
import numpy as np


def perspective(image, points):
    """
    Перспективное преобразование изображения.

    points:
        [
            (x1,y1),
            (x2,y2),
            (x3,y3),
            (x4,y4)
        ]

    порядок:

        0 ----- 1
        |       |
        |       |
        3 ----- 2
    """

    if image is None:
        return None

    h, w = image.shape[:2]

    src = np.float32(
        [
            [0, 0],
            [w - 1, 0],
            [w - 1, h - 1],
            [0, h - 1],
        ]
    )

    dst = np.float32(points)

    matrix = cv2.getPerspectiveTransform(
        src,
        dst,
    )

    xs = dst[:, 0]
    ys = dst[:, 1]

    min_x = int(xs.min())
    min_y = int(ys.min())

    max_x = int(xs.max())
    max_y = int(ys.max())

    width = max(max_x - min_x, 1)
    height = max(max_y - min_y, 1)

    translated = dst.copy()

    translated[:, 0] -= min_x
    translated[:, 1] -= min_y

    matrix = cv2.getPerspectiveTransform(
        src,
        translated,
    )

    result = cv2.warpPerspective(
        image,
        matrix,
        (width, height),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE,
    )

    return result