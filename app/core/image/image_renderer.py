from PySide6.QtGui import QPixmap

from app.models.book import Book

from .geometry_engine import GeometryEngine
from .qimage_converter import numpy_to_pixmap


class ImageRenderer:
    """
    Преобразует Book в QPixmap.

    UI никогда не работает напрямую
    с OpenCV.
    """

    def __init__(self):

        self.engine = GeometryEngine()

    # ---------------------------------------------------------

    def render(self, book: Book) -> QPixmap:

        image = self.engine.render(book)

        if image is None:
            return QPixmap()

        return numpy_to_pixmap(image)

    # ---------------------------------------------------------

    def render_copy(self, book: Book):

        pixmap = self.render(book)

        return pixmap.copy()