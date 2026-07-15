from __future__ import annotations

from app.core.image.trimmer import Trimmer

import cv2
import numpy as np

from app.models.book import Book
from .geometry_engine import GeometryEngine
from .background_remover import BackgroundRemover
from .debug_pipeline import DebugPipeline


class ExportEngine:
    """
    Подготавливает изображение книги
    для сохранения.

    Не изменяет размеры книги.
    Изменяется только размер холста.
    """

    SQUARE_SIZE = 2000

    PORTRAIT_WIDTH = 1500
    PORTRAIT_HEIGHT = 2000
    
    TOP_MARGIN = 150
    SIDE_MARGIN = 80
    BOTTOM_MARGIN = 80

    def __init__(self):
        self.geometry = GeometryEngine()
        
    # -----------------------------------------------------

    @staticmethod
    def ensure_rgba(image):
        """
        Привести изображение к BGRA.
        """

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

    # -----------------------------------------------------

    @staticmethod
    def paste(canvas, image, x, y):
        """
        Безопасно вставить изображение в холст.
        Если изображение выходит за границы,
        лишнее автоматически обрезается.
        """

        h, w = image.shape[:2]

        x1 = max(0, x)
        y1 = max(0, y)

        x2 = min(canvas.shape[1], x + w)
        y2 = min(canvas.shape[0], y + h)

        if x1 >= x2 or y1 >= y2:
            return

        sx1 = x1 - x
        sy1 = y1 - y

        sx2 = sx1 + (x2 - x1)
        sy2 = sy1 + (y2 - y1)

        canvas[
            y1:y2,
            x1:x2,
        ] = image[
            sy1:sy2,
            sx1:sx2,
        ]

    # -----------------------------------------------------

    @staticmethod
    def create_shadow(image):

        image = ExportEngine.ensure_rgba(image)

        alpha = image[:, :, 3]

        shadow = np.zeros_like(image)

        shadow[:, :, 3] = alpha

        #
        # Делаем тень мягкой
        #

        shadow = cv2.GaussianBlur(
            shadow,
            (51, 51),
            20,
        )

        #
        # Немного затемняем
        #

        shadow[:, :, 3] = (
            shadow[:, :, 3] * 0.55
        ).astype(np.uint8)

        return shadow


    # -----------------------------------------------------

    def make_square_canvas(
        self,
        image,
        background=(0, 0, 0, 0),
    ):

        image = self.ensure_rgba(image)

        image = Trimmer.trim(image)
        
        h, w = image.shape[:2]

        canvas = np.zeros(
            (
                self.SQUARE_SIZE,
                self.SQUARE_SIZE,
                4,
            ),
            dtype=np.uint8,
        )

        if len(background) == 4:
            canvas[:] = background
            
        x = (self.SQUARE_SIZE - w) // 2

        #
        # Верхнее поле около 150 px
        #

        y = self.TOP_MARGIN
        
        shadow = self.create_shadow(image)

        self.paste(
            canvas,
            shadow,
            x + 18,
            y + 18,
        )

        self.paste(
            canvas,
            image,
            x,
            y,
        )

        return canvas

    # -----------------------------------------------------

    def make_portrait_canvas(
        self,
        image,
        background=(255, 255, 255),
    ):

        image = self.ensure_rgba(image)

        image = Trimmer.trim(image)

        h, w = image.shape[:2]

        canvas = np.full(
            (
                self.PORTRAIT_HEIGHT,
                self.PORTRAIT_WIDTH,
                3,
            ),
            background,
            dtype=np.uint8,
        )

        x = (self.PORTRAIT_WIDTH - w) // 2

        #
        # Верхнее поле такое же
        #

        y = self.TOP_MARGIN

        shadow = self.create_shadow(image)

        self.paste(
            canvas,
            shadow[:, :, :3],
            x + 18,
            y + 18,
        )

        self.paste(
            canvas,
            image[:, :, :3],
            x,
            y,
        )

        return canvas
        
    # -----------------------------------------------------

    def save_square(
        self,
        image,
        filename,
    ):

        canvas = self.make_square_canvas(image)

        DebugPipeline.save(
            "07_canvas.png",
            canvas,
        )

        ok = cv2.imwrite(
            str(filename),
            canvas,
        )

        return ok
        
        
    # -----------------------------------------------------

    def save_portrait(
        self,
        image,
        filename,
    ):
        """
        Сохранить изображение 3×4 JPG.
        """

        canvas = self.make_portrait_canvas(image)

        ok = cv2.imwrite(
            str(filename),
            canvas,
            [
                cv2.IMWRITE_JPEG_QUALITY,
                98,
            ],
        )

        return ok
        
    # -----------------------------------------------------

    def export_square(
        self,
        book: Book,
        filename,
    ):
        """
        Экспорт квадратного PNG.
        """

        image = self.geometry.render(book)

        if image is None:
            return False

        image = BackgroundRemover.remove(image)

        return self.save_square(
            image,
            filename,
        )
        
    # -----------------------------------------------------

    def export_portrait(
        self,
        book: Book,
        filename,
    ):
        """
        Экспорт изображения 3×4 JPG.
        """

        image = self.geometry.render(book)

        if image is None:
            return False
            
        image = BackgroundRemover.remove(image)

        return self.save_portrait(
            image,
            filename,
        )
        
    # -----------------------------------------------------

    def export(
        self,
        book: Book,
        square_filename,
        portrait_filename,
    ):
        """
        Экспортировать книгу во все форматы.
        """

        image = self.geometry.render(book)

        if image is None:
            return False
            
        image = BackgroundRemover.remove(image)

        ok1 = self.save_square(
            image,
            square_filename,
        )

        ok2 = self.save_portrait(
            image,
            portrait_filename,
        )

        return ok1 and ok2