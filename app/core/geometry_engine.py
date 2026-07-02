from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import cv2
import numpy as np


@dataclass
class RenderResult:
    """
    Результат обработки изображения.
    """

    image: np.ndarray


class GeometryEngine:
    """
    Геометрическая обработка изображения.

    Пока поддерживается:

    • поворот

    В следующих версиях будут добавлены:

    • перспектива
    • обрезка
    • прозрачный фон
    • тень
    """

    def __init__(self):

        self.original: Optional[np.ndarray] = None

    # ---------------------------------------------------------

    def set_image(self, image: np.ndarray):

        if image is None:
            raise ValueError("image is None")

        self.original = image.copy()

    # ---------------------------------------------------------

    def render(self, state) -> RenderResult:

        if self.original is None:
            raise RuntimeError("Original image is not loaded.")

        image = self.original.copy()

        image = self._apply_rotation(
            image,
            state.rotation,
        )

        # Следующий этап:
        #
        # image = self._apply_perspective(
        #     image,
        #     state.perspective,
        # )

        return RenderResult(image)

    # =========================================================
    # Internal
    # =========================================================

    def _apply_rotation(
        self,
        image: np.ndarray,
        angle: float,
    ) -> np.ndarray:

        if abs(angle) < 0.0001:
            return image

        h, w = image.shape[:2]

        matrix = cv2.getRotationMatrix2D(
            (w / 2, h / 2),
            angle,
            1.0,
        )

        return cv2.warpAffine(
            image,
            matrix,
            (w, h),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REPLICATE,
        )

    # ---------------------------------------------------------

    def rotate(self, angle: float) -> np.ndarray:
        """
        Совместимость со старым API.
        """

        if self.original is None:
            raise RuntimeError("Original image is not loaded.")

        return self._apply_rotation(
            self.original.copy(),
            angle,
        )

    # ---------------------------------------------------------

    def perspective(
        self,
        src_points,
        dst_points,
    ) -> np.ndarray:
        """
        Пока оставлено для совместимости.
        В следующем релизе будет встроено в render().
        """

        if self.original is None:
            raise RuntimeError("Original image is not loaded.")

        matrix = cv2.getPerspectiveTransform(
            np.float32(src_points),
            np.float32(dst_points),
        )

        w = int(max(dst_points[1][0], dst_points[2][0]))
        h = int(max(dst_points[2][1], dst_points[3][1]))

        return cv2.warpPerspective(
            self.original,
            matrix,
            (w, h),
            flags=cv2.INTER_LINEAR,
            borderMode=cv2.BORDER_REPLICATE,
        )