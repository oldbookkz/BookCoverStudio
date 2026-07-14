from __future__ import annotations

import cv2
import numpy as np


class BookCutout:
    """
    Автоматическое вырезание книги из фотографии.

    На вход:
        BGR или BGRA изображение.

    На выход:
        BGRA изображение с альфа-каналом.
    """

    def __init__(self):

        #
        # Минимальная площадь книги.
        # Все более мелкие объекты
        # будут отброшены.
        #

        self.min_area = 50000

    # ---------------------------------------------------------

    def process(self, image):

        if image is None:
            return None

        #
        # Приводим к BGR
        #

        if len(image.shape) == 2:

            image = cv2.cvtColor(
                image,
                cv2.COLOR_GRAY2BGR,
            )

        elif image.shape[2] == 4:

            image = image[:, :, :3]

        #
        # Строим маску
        #

        mask = self._build_initial_mask(image)

        if mask is None:
            return None

        #
        # Очищаем маску
        #

        mask = self._cleanup_mask(mask)

        #
        # Оставляем только книгу
        #

        #
        # Создаем PNG
        #

        return self._make_rgba(
            image,
            mask,
        )

    # ---------------------------------------------------------

    def _build_initial_mask(
        self,
        image,
    ):
        """
        Поиск книги по внешнему контуру.
        Если не удалось — используем Otsu.
        """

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

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        if contours:

            contour = max(
                contours,
                key=cv2.contourArea,
            )

            area = cv2.contourArea(contour)

            if area > self.min_area:

                mask = np.zeros(
                    gray.shape,
                    np.uint8,
                )

                cv2.drawContours(
                    mask,
                    [contour],
                    -1,
                    255,
                    -1,
                )

                return mask

        #
        # Резервный вариант
        #

        _, mask = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU,
        )

        h, w = mask.shape

        border = np.concatenate(
            (
                mask[0],
                mask[h - 1],
                mask[:, 0],
                mask[:, w - 1],
            )
        )

        if np.mean(border) > 127:

            mask = cv2.bitwise_not(mask)

        return mask
    # ---------------------------------------------------------

    def _cleanup_mask(
        self,
        mask,
    ):
        kernel = np.ones(
            (5, 5),
            np.uint8,
        )

        mask = cv2.morphologyEx(
            mask,
            cv2.MORPH_CLOSE,
            kernel,
            iterations=2,
        )

        mask = cv2.morphologyEx(
            mask,
            cv2.MORPH_OPEN,
            kernel,
            iterations=1,
        )

        return self._largest_component(mask)

    # ---------------------------------------------------------

    def _largest_component(
        self,
        mask,
    ):
        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        if not contours:
            return mask

        contour = max(
            contours,
            key=cv2.contourArea,
        )

        if cv2.contourArea(contour) < self.min_area:
            return mask

        result = np.zeros_like(mask)

        cv2.drawContours(
            result,
            [contour],
            -1,
            255,
            -1,
        )

        return result

    # ---------------------------------------------------------

    def _make_rgba(
        self,
        image,
        mask,
    ):
        b, g, r = cv2.split(image)

        return cv2.merge(
            (
                b,
                g,
                r,
                mask,
            )
        )