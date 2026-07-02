from pathlib import Path

import cv2
import numpy as np

from .rotate import rotate
from .perspective import perspective


class ImageProcessor:
    """
    Центральный движок обработки изображений.

    Все изменения изображения выполняются здесь.
    UI только отображает результат.
    """

    def __init__(self):

        self.original = None
        self.image = None

        self.history = []

    # ---------------------------------------------------------

    def load(self, filename):

        filename = str(Path(filename))

        self.original = cv2.imread(
            filename,
            cv2.IMREAD_UNCHANGED,
        )

        if self.original is None:
            return False

        self.image = self.original.copy()

        self.history.clear()

        return True

    # ---------------------------------------------------------

    def push_history(self):

        if self.image is None:
            return

        self.history.append(
            self.image.copy()
        )

    # ---------------------------------------------------------

    def undo(self):

        if not self.history:
            return

        self.image = self.history.pop()

    # ---------------------------------------------------------

    def reset(self):

        if self.original is None:
            return

        self.image = self.original.copy()

        self.history.clear()

    # ---------------------------------------------------------

    def rotate(self, angle):

        if self.image is None:
            return

        self.push_history()

        self.image = rotate(
            self.image,
            angle,
        )

    # ---------------------------------------------------------

    def perspective(self, points):

        if self.image is None:
            return

        self.push_history()

        self.image = perspective(
            self.image,
            points,
        )

    # ---------------------------------------------------------

    def result(self):

        return self.image

    # ---------------------------------------------------------

    @property
    def width(self):

        if self.image is None:
            return 0

        return self.image.shape[1]

    # ---------------------------------------------------------

    @property
    def height(self):

        if self.image is None:
            return 0

        return self.image.shape[0]

    # ---------------------------------------------------------

    @property
    def channels(self):

        if self.image is None:
            return 0

        if len(self.image.shape) == 2:
            return 1

        return self.image.shape[2]

    # ---------------------------------------------------------

    def copy(self):

        if self.image is None:
            return None

        return self.image.copy()