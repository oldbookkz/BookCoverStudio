from __future__ import annotations
from .debug_pipeline import DebugPipeline

import cv2
import numpy as np


class BackgroundRemover:
    """
    Автоматическое удаление фона.

    После GeometryEngine книга уже выпрямлена,
    поэтому задача сводится к поиску внешнего
    контура книги.

    На вход:
        BGR / BGRA изображение.

    На выход:
        RGBA изображение без фона.
    """

    # ---------------------------------------------------------

    @staticmethod
    def ensure_bgra(image):

        if image is None:
            return None

        if len(image.shape) == 2:
            return cv2.cvtColor(
                image,
                cv2.COLOR_GRAY2BGRA,
            )

        if image.shape[2] == 3:
            return cv2.cvtColor(
                image,
                cv2.COLOR_BGR2BGRA,
            )

        return image

    # ---------------------------------------------------------

    @staticmethod
    def estimate_background(image):
        """
        Оценка цвета фона по рамке изображения.
        """

        h, w = image.shape[:2]

        border = max(
            20,
            min(h, w) // 40,
        )

        samples = np.concatenate(
            (
                image[:border].reshape(
                    -1,
                    image.shape[2],
                ),
                image[h-border:].reshape(
                    -1,
                    image.shape[2],
                ),
                image[:, :border].reshape(
                    -1,
                    image.shape[2],
                ),
                image[:, w-border:].reshape(
                    -1,
                    image.shape[2],
                ),
            ),
            axis=0,
        )

        return np.median(
            samples,
            axis=0,
        )

    # ---------------------------------------------------------

    @staticmethod
    def create_gradient(gray):
        """
        Градиент Sobel.
        """

        gx = cv2.Sobel(
            gray,
            cv2.CV_32F,
            1,
            0,
            ksize=3,
        )

        gy = cv2.Sobel(
            gray,
            cv2.CV_32F,
            0,
            1,
            ksize=3,
        )

        grad = cv2.magnitude(
            gx,
            gy,
        )

        grad = cv2.normalize(
            grad,
            None,
            0,
            255,
            cv2.NORM_MINMAX,
        )

        return grad.astype(
            np.uint8,
        )

    # ---------------------------------------------------------

    @staticmethod
    def largest_component(mask):
        """
        Оставить самый большой объект.
        """

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        if not contours:
            return mask

        largest = max(
            contours,
            key=cv2.contourArea,
        )

        clean = np.zeros_like(mask)

        cv2.drawContours(
            clean,
            [largest],
            -1,
            255,
            thickness=cv2.FILLED,
        )

        return clean

    # ---------------------------------------------------------

    @staticmethod
    def create_mask(image):
        """
        Построить маску книги.
        """

        image = BackgroundRemover.ensure_bgra(image)

        bgr = image[:, :, :3]

        #
        # LAB лучше разделяет фон и книгу
        #

        lab = cv2.cvtColor(
            bgr,
            cv2.COLOR_BGR2LAB,
        )

        l = lab[:, :, 0]

        #
        # Локальное повышение контраста
        #

        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8),
        )

        l = clahe.apply(l)

        #
        # Немного сгладим шум
        #

        l = cv2.GaussianBlur(
            l,
            (5, 5),
            0,
        )

        #
        # Строим градиент
        #

        grad = BackgroundRemover.create_gradient(l)

        #
        # Автоматический порог
        #

        _, mask = cv2.threshold(
            grad,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU,
        )

        #
        # Соединяем разрывы
        #

        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (7, 7),
        )

        mask = cv2.morphologyEx(
            mask,
            cv2.MORPH_CLOSE,
            kernel,
            iterations=2,
        )

        #
        # Находим внешний контур
        #

        mask = BackgroundRemover.largest_component(
            mask,
        )

        #
        # Немного расширяем,
        # чтобы не потерять края книги
        #

        mask = cv2.dilate(
            mask,
            kernel,
            iterations=1,
        )

        #
        # Сглаживаем контур
        #

        mask = cv2.GaussianBlur(
            mask,
            (9, 9),
            0,
        )

        #
        # Возвращаем обратно
        # бинарную маску
        #

        _, mask = cv2.threshold(
            mask,
            120,
            255,
            cv2.THRESH_BINARY,
        )

        return mask

    # ---------------------------------------------------------

    @staticmethod
    def remove(image):
        """
        Удалить фон.

        Возвращает BGRA изображение
        с альфа-каналом.
        """

        image = BackgroundRemover.ensure_bgra(image)

        mask = BackgroundRemover.create_mask(image)

        if mask is None:
            return image

        rgba = image.copy()

        rgba[:, :, 3] = mask
        rgba[mask == 0, :3] = 0

        return rgba

    # ---------------------------------------------------------

    @staticmethod
    def save_debug(image, folder):
        """
        Сохранить промежуточные результаты.
        """

        from pathlib import Path

        folder = Path(folder)

        folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        image = BackgroundRemover.ensure_bgra(image)

        mask = BackgroundRemover.create_mask(image)

        cutout = image.copy()

        cutout[:, :, 3] = mask
        cutout[mask == 0, :3] = 0

        DebugPipeline.save(
            "01_original.png",
            image[:, :, :3],
        )

        DebugPipeline.save(
            "04_mask.png",
            mask,
        )

        DebugPipeline.save(
            "05_cutout.png",
            cutout,
        )

    # ---------------------------------------------------------

    @staticmethod
    def debug(image):
        """
        Вернуть одновременно
        маску и вырезанную книгу.
        """

        image = BackgroundRemover.ensure_bgra(image)

        mask = BackgroundRemover.create_mask(image)

        rgba = image.copy()

        rgba[:, :, 3] = mask
        rgba[mask == 0, :3] = 0

        return mask, rgba