from __future__ import annotations

import cv2
import numpy as np


class BookDetector:
    """
    Автоматический поиск книги на фотографии.

    Возвращает четыре угла книги
    в порядке:

        TL ─── TR
        │       │
        BL ─── BR

    Если книгу найти не удалось —
    возвращает None.
    """

    # ---------------------------------------------------------

    @staticmethod
    def _order_points(points: np.ndarray) -> np.ndarray:
        """
        Сортировка углов:

        TL
        TR
        BR
        BL
        """

        pts = np.asarray(points, dtype=np.float32)

        s = pts.sum(axis=1)
        diff = np.diff(pts, axis=1).reshape(-1)

        ordered = np.zeros((4, 2), dtype=np.float32)

        # Top Left
        ordered[0] = pts[np.argmin(s)]

        # Bottom Right
        ordered[2] = pts[np.argmax(s)]

        # Top Right
        ordered[1] = pts[np.argmin(diff)]

        # Bottom Left
        ordered[3] = pts[np.argmax(diff)]

        return ordered

    # ---------------------------------------------------------

    @staticmethod
    def detect(image):

        if image is None:
            return None

        original_h, original_w = image.shape[:2]

        #
        # Уменьшаем изображение для скорости
        #

        max_size = 1200

        scale = 1.0

        if max(original_w, original_h) > max_size:

            scale = max_size / max(original_w, original_h)

            image = cv2.resize(
                image,
                None,
                fx=scale,
                fy=scale,
                interpolation=cv2.INTER_AREA,
            )

        #
        # Серый
        #

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        #
        # Немного сгладим шум
        #

        gray = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        #
        # Границы
        #

        edges = cv2.Canny(
            gray,
            60,
            180,
        )

        #
        # Закрываем разрывы
        #

        kernel = np.ones((5, 5), np.uint8)

        edges = cv2.dilate(edges, kernel, iterations=1)
        edges = cv2.erode(edges, kernel, iterations=1)

        #
        # Контуры
        #

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        if not contours:
            return None

        #
        # Самые большие сначала
        #

        contours = sorted(
            contours,
            key=cv2.contourArea,
            reverse=True,
        )

        for contour in contours[:20]:

            perimeter = cv2.arcLength(
                contour,
                True,
            )

            approx = cv2.approxPolyDP(
                contour,
                0.02 * perimeter,
                True,
            )

            #
            # Ищем четырехугольник
            #

            if len(approx) != 4:
                continue

            pts = approx.reshape(4, 2).astype(np.float32)

            #
            # Всегда приводим углы к порядку:
            # TL → TR → BR → BL
            #

            pts = BookDetector._order_points(pts)

            #
            # Возвращаем координаты
            # в полном размере изображения
            #

            pts /= scale

            return [
                (float(x), float(y))
                for x, y in pts
            ]

        return None