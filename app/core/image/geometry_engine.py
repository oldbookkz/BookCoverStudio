from pathlib import Path

import cv2

from app.models.book import Book

from .rotate import rotate
from .perspective import perspective


class GeometryEngine:
    """
    Геометрический движок BookCoverStudio.

    Никогда не изменяет оригинальное изображение.

    Всегда строит новое изображение
    из параметров BookState.
    """

    def __init__(self):

        self.image = None

    # ---------------------------------------------------------

    def load(self, filename):

        filename = str(Path(filename))

        try:

            image = cv2.imread(
                filename,
                cv2.IMREAD_UNCHANGED,
            )

        except Exception:

            return None

        if image is None:
            return None

        return image

    # ---------------------------------------------------------

    def render(self, book: Book):

        image = self.load(book.filename)

        if image is None:
            return None

        state = book.state

        # ------------------------------------
        # Поворот
        # ------------------------------------

        if abs(state.rotation) > 0.0001:

            image = rotate(
                image,
                state.rotation,
            )

        # ------------------------------------
        # Перспектива
        # ------------------------------------

        if state.has_perspective():

            image = perspective(
                image,
                state.perspective,
            )

        return image

    # ---------------------------------------------------------

    def render_copy(self, book):

        image = self.render(book)

        if image is None:
            return None

        return image.copy()