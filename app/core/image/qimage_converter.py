import cv2

from PySide6.QtGui import (
    QImage,
    QPixmap,
)


def numpy_to_qimage(image):
    """
    Преобразование numpy -> QImage.

    Поддерживаются:

    BGR
    BGRA
    Gray
    """

    if image is None:
        return QImage()

    if len(image.shape) == 2:

        h, w = image.shape

        bytes_per_line = w

        return QImage(
            image.data,
            w,
            h,
            bytes_per_line,
            QImage.Format_Grayscale8,
        ).copy()

    h, w, ch = image.shape

    if ch == 3:

        rgb = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB,
        )

        return QImage(
            rgb.data,
            w,
            h,
            rgb.strides[0],
            QImage.Format_RGB888,
        ).copy()

    if ch == 4:

        rgba = cv2.cvtColor(
            image,
            cv2.COLOR_BGRA2RGBA,
        )

        return QImage(
            rgba.data,
            w,
            h,
            rgba.strides[0],
            QImage.Format_RGBA8888,
        ).copy()

    return QImage()


# ---------------------------------------------------------


def numpy_to_pixmap(image):

    return QPixmap.fromImage(
        numpy_to_qimage(image)
    )