from __future__ import annotations

import cv2
import numpy as np


class BookDetector:
    """
    Поиск книги по её внешним границам.
    Пока только обнаружение контура.
    """

    def __init__(self):

        self.min_area = 50000

    # ---------------------------------------------------------

    def detect(
        self,
        image,
    ):

        if image is None:
            return None

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        gray = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        edges = cv2.Canny(
            gray,
            40,
            120,
        )

        kernel = np.ones(
            (5, 5),
            np.uint8,
        )

        edges = cv2.morphologyEx(
            edges,
            cv2.MORPH_CLOSE,
            kernel,
            iterations=2,
        )

        return self._find_best_contour(edges)
        
    # ---------------------------------------------------------
    
    def _find_best_contour(
        self,
        edges,
    ):
        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        if not contours:
            return None

        best = None
        best_score = -1.0

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < self.min_area:
                continue

            perimeter = cv2.arcLength(
                contour,
                True,
            )

            approx = cv2.approxPolyDP(
                contour,
                0.02 * perimeter,
                True,
            )

            score = 0.0

            #
            # Чем больше площадь —
            # тем лучше.
            #

            score += area / 1000.0

            #
            # Выпуклый контур.
            #

            if cv2.isContourConvex(approx):
                score += 50.0

            #
            # Предпочитаем четырехугольники.
            #

            if len(approx) == 4:
                score += 100.0

            #
            # Насколько хорошо контур
            # заполняет свой прямоугольник.
            #

            x, y, w, h = cv2.boundingRect(approx)

            rect_area = w * h

            if rect_area > 0:

                fill = area / rect_area

                score += fill * 120.0
            #
            # Близость центра контура
            # к центру фотографии.
            #

            cx = x + w / 2.0
            cy = y + h / 2.0

            image_h, image_w = edges.shape[:2]

            dx = abs(cx - image_w / 2.0)
            dy = abs(cy - image_h / 2.0)

            distance = np.hypot(dx, dy)

            max_distance = np.hypot(
                image_w / 2.0,
                image_h / 2.0,
            )

            score += (
                1.0 - distance / max_distance
            ) * 40.0
            
            #
            # Штраф за слишком узкие
            # и слишком широкие фигуры.
            #

            ratio = w / h

            if 0.35 <= ratio <= 0.90:
                score += 40.0

            if score > best_score:

                rect = cv2.minAreaRect(contour)

                box = cv2.boxPoints(rect)

                box = np.int32(box)

                best_score = score
                best = box

        return best

    # ---------------------------------------------------------

    def _find_lines(
        self,
        edges,
    ):
        lines = cv2.HoughLinesP(
            edges,
            1,
            np.pi / 180,
            threshold=100,
            minLineLength=200,
            maxLineGap=20,
        )

        if lines is None:
            return None

        result = []

        for line in lines:

            x1, y1, x2, y2 = line[0]

            length = np.hypot(
                x2 - x1,
                y2 - y1,
            )

            if length < 150:
                continue

            result.append(
                (
                    x1,
                    y1,
                    x2,
                    y2,
                    length,
                )
            )

        return result

    # ---------------------------------------------------------
