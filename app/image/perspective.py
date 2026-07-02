import cv2
import numpy as np


def warp_perspective(image, points):
    """
    Перспективное преобразование изображения.

    image  -> numpy.ndarray (BGR)
    points -> [(x,y), (x,y), (x,y), (x,y)]

    Порядок:
        левый верх
        правый верх
        правый низ
        левый низ
    """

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

    matrix = cv2.getPerspectiveTransform(src, dst)

    min_x = int(min(p[0] for p in points))
    min_y = int(min(p[1] for p in points))

    max_x = int(max(p[0] for p in points))
    max_y = int(max(p[1] for p in points))

    width = max(max_x - min_x, 1)
    height = max(max_y - min_y, 1)

    translated = dst.copy()

    translated[:, 0] -= min_x
    translated[:, 1] -= min_y

    matrix = cv2.getPerspectiveTransform(src, translated)

    result = cv2.warpPerspective(
        image,
        matrix,
        (width, height),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_TRANSPARENT,
    )

    return result