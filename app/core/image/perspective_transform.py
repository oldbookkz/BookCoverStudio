from __future__ import annotations

import cv2
import numpy as np


class PerspectiveTransform:
    """
    Исправление перспективы изображения.

    Пока независимый модуль.
    GeometryEngine подключит его позже.
    """

    @staticmethod
    def transform(
        image: np.ndarray,
        src_points,
    ) -> np.ndarray:

        if image is None:
            return None

        if len(src_points) != 4:
            return image.copy()

        pts = np.float32(src_points)

        width_top = np.linalg.norm(pts[1] - pts[0])
        width_bottom = np.linalg.norm(pts[2] - pts[3])

        height_left = np.linalg.norm(pts[3] - pts[0])
        height_right = np.linalg.norm(pts[2] - pts[1])

        width = int(max(width_top, width_bottom))
        height = int(max(height_left, height_right))

        if width <= 0 or height <= 0:
            return image.copy()

        dst = np.float32(
            [
                [0, 0],
                [width - 1, 0],
                [width - 1, height - 1],
                [0, height - 1],
            ]
        )

        matrix = cv2.getPerspectiveTransform(
            pts,
            dst,
        )

        return cv2.warpPerspective(
            image,
            matrix,
            (width, height),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REPLICATE,
        )