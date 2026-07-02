from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPen
from PySide6.QtWidgets import QGraphicsPixmapItem

from app.core.image.image_renderer import ImageRenderer
from app.models.book import Book
from app.ui.perspective_overlay import PerspectiveOverlay


class BookItem(QGraphicsPixmapItem):

    def __init__(self, book: Book):
        super().__init__()

        self.book = book

        self.renderer = ImageRenderer()

        self.overlay = None
        self.perspective_enabled = False

        self.setTransformationMode(Qt.SmoothTransformation)

        self.setAcceptHoverEvents(True)

        self.setFlag(
            QGraphicsPixmapItem.GraphicsItemFlag.ItemIsSelectable,
            True,
        )

        self.setFlag(
            QGraphicsPixmapItem.GraphicsItemFlag.ItemIsFocusable,
            True,
        )

    # ---------------------------------------------------------

    def load_pixmap(self):

        self.refresh_preview()

        if self.pixmap().isNull():
            return False

        self.book.set_size(
            self.pixmap().width(),
            self.pixmap().height(),
        )

        self.setTransformOriginPoint(
            self.boundingRect().center()
        )

        self.update_transform()

        return True

    # ---------------------------------------------------------

    def refresh_preview(self):
        """
        Перестраивает изображение через ImageRenderer.
        """

        pixmap = self.renderer.render(self.book)

        if pixmap.isNull():
            return

        self.setPixmap(pixmap)

        self.setTransformOriginPoint(
            self.boundingRect().center()
        )

        if self.overlay:
            self.overlay.setZValue(1000)

        self.update()

    # ---------------------------------------------------------

    def update_transform(self):

        self.setRotation(
            self.book.state.rotation
        )

    # ---------------------------------------------------------

    def rotate(self, angle):

        self.book.rotate(angle)

        self.update_transform()

    # ---------------------------------------------------------

    def reset_rotation(self):

        self.book.reset_rotation()

        self.update_transform()

    # =========================================================
    # Perspective
    # =========================================================

    def enable_perspective(self):

        if self.overlay:
            return

        self.overlay = PerspectiveOverlay(
            self.boundingRect(),
            self.perspective_changed,
        )

        self.overlay.setParentItem(self)

        self.perspective_enabled = True

    # ---------------------------------------------------------

    def disable_perspective(self):

        if self.overlay:

            if self.scene():
                self.scene().removeItem(self.overlay)

            self.overlay = None

        self.perspective_enabled = False

    # ---------------------------------------------------------

    def perspective_changed(self, points):

        self.book.state.perspective = points

        #
        # Пока PerspectiveTransform ещё
        # не подключён к GeometryEngine.
        # Но сразу обновляем предпросмотр.
        #

        self.refresh_preview()

    # ---------------------------------------------------------

    def paint(self, painter, option, widget=None):

        super().paint(painter, option, widget)

        if not self.isSelected():
            return

        pen = QPen(QColor(0, 180, 255))
        pen.setWidth(2)

        painter.setPen(pen)

        painter.setBrush(Qt.NoBrush)

        painter.drawRect(self.boundingRect())