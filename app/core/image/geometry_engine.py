from pathlib import Path

import cv2

from app.models.book import Book

from .rotate import rotate
from .perspective import perspective
from .perspective_transform import PerspectiveTransform


class GeometryEngine:
    """
    Геометрический движок BookCoverStudio.

    Загружает изображение только один раз.
    Повторные операции используют кэш.
    """

    #
    # Общий кэш изображений
    #
    _cache: dict[str, any] = {}

    def __init__(self):
        pass

    # ---------------------------------------------------------

    @classmethod
    def clear_cache(cls):
        """Очистить кэш изображений."""
        cls._cache.clear()

    # ---------------------------------------------------------

    @classmethod
    def load(cls, filename):

        filename = str(Path(filename).resolve())

        #
        # Уже загружено
        #

        if filename in cls._cache:
            return cls._cache[filename]

        #
        # Загружаем
        #

        try:

            image = cv2.imread(
                filename,
                cv2.IMREAD_UNCHANGED,
            )

        except Exception:

            return None

        if image is None:
            return None

        #
        # Сохраняем в кэш
        #

        cls._cache[filename] = image

        return image

    # ---------------------------------------------------------

    def render(self, book: Book):

        source = self.load(book.filename)

        if source is None:
            return None

        #
        # Работаем только с копией,
        # оригинал в кэше никогда
        # не изменяется.
        #

        image = source.copy()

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
            
        elif book.detected and book.detected_corners:

            image = PerspectiveTransform.transform(
                image,
                book.detected_corners,
            )

        return image

    # ---------------------------------------------------------

    def render_copy(self, book):

        image = self.render(book)

        if image is None:
            return None

        return image.copy()