from app.models.book import Book

from .geometry_engine import GeometryEngine


class RenderEngine:
    """
    Главный движок визуализации BookCoverStudio.

    Получает Book и возвращает готовое изображение.
    В дальнейшем здесь будут подключаться:

        • Geometry
        • Crop
        • Background
        • Shadow
        • Export

    Пока используется только GeometryEngine.
    """

    def __init__(self):

        self.geometry = GeometryEngine()

    # ---------------------------------------------------------

    def render(self, book: Book):

        if book is None:
            return None

        image = self.geometry.render(book)

        if image is None:
            return None

        return image

    # ---------------------------------------------------------

    def render_copy(self, book: Book):

        image = self.render(book)

        if image is None:
            return None

        return image.copy()

    # ---------------------------------------------------------

    def reset(self):

        """
        Зарезервировано под будущие кэши.
        """

        pass