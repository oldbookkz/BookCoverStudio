import cv2
import numpy as np


class Trimmer:
    """
    Обрезка изображения по альфа-каналу.
    """

    @staticmethod
    def trim(image, padding=10):
        """
        Универсальная обрезка изображения.

        Если есть альфа-канал — обрезает по нему.
        Иначе возвращает изображение без изменений.
        """

        if image is None:
            return image

        if len(image.shape) < 3:
            return image

        if image.shape[2] == 4:
            return Trimmer.trim_alpha(
                image,
                padding,
            )

        return image

    @staticmethod
    def trim_alpha(image, padding=10):
        """
        Удаляет пустые прозрачные поля вокруг книги.

        image - BGRA
        padding - прозрачная рамка вокруг книги
        """

        if image is None:
            return image

        if image.shape[2] != 4:
            return image

        alpha = image[:, :, 3]

        ys, xs = np.where(alpha > 0)

        if len(xs) == 0 or len(ys) == 0:
            return image

        left = int(xs.min())
        right = int(xs.max())
        top = int(ys.min())
        bottom = int(ys.max())

        cropped = image[
            top:bottom + 1,
            left:right + 1
        ]

        result = cv2.copyMakeBorder(
            cropped,
            padding,
            padding,
            padding,
            padding,
            borderType=cv2.BORDER_CONSTANT,
            value=(0, 0, 0, 0)
        )

        return result