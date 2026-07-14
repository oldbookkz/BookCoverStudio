from pathlib import Path

from app.ui.selection_rect import SelectionRect

from PySide6.QtCore import Qt, QLineF
from PySide6.QtGui import QPainter, QPen
from PySide6.QtWidgets import (
    QGraphicsScene,
    QGraphicsView,
)

from app.models.book import Book
from app.ui.book_item import BookItem


class ImageView(QGraphicsView):
    """
    Центральное окно просмотра книги.
    """

    MIN_ZOOM = -10
    MAX_ZOOM = 30

    def __init__(self, parent=None):
        super().__init__(parent)

        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.selection_rect = SelectionRect()
        self.scene.addItem(self.selection_rect)

        self.book = None
        self.book_item = None

        self._zoom = 0

        self.grid_visible = False
        self.guides_visible = False
        self.perspective_mode = False

        self.setBackgroundBrush(Qt.black)

        self.setRenderHint(QPainter.Antialiasing)
        self.setRenderHint(QPainter.SmoothPixmapTransform)

        self.setDragMode(QGraphicsView.ScrollHandDrag)

        self.setTransformationAnchor(
            QGraphicsView.AnchorUnderMouse
        )

        self.setResizeAnchor(
            QGraphicsView.AnchorViewCenter
        )

        # ------------------------------------------------
        # Очень важно для работы горячих клавиш
        # ------------------------------------------------

        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()

    # ----------------------------------------------------

    def clear(self):

        self.scene.clear()

        self.book = None
        self.book_item = None

        self._zoom = 0

        self.perspective_mode = False

    # ----------------------------------------------------

    def load_image(self, filename):

        self.clear()

        self.book = Book(Path(filename))

        self.book_item = BookItem(self.book)

        if not self.book_item.load_pixmap():
            return False

        self.scene.addItem(self.book_item)

        self.scene.setSceneRect(
            self.book_item.boundingRect()
        )

        self.reset_view()

        # после открытия книги сразу получаем фокус
        self.setFocus()

        return True

    # ----------------------------------------------------

    def mousePressEvent(self, event):

        # после любого клика возвращаем фокус
        self.setFocus()

        super().mousePressEvent(event)

    # ----------------------------------------------------

    def resizeEvent(self, event):

        super().resizeEvent(event)

        if self.book_item and self._zoom == 0:
            self.fitInView(
                self.book_item,
                Qt.KeepAspectRatio,
            )

    # ----------------------------------------------------

    def reset_view(self):

        self.resetTransform()

        self._zoom = 0

        if self.book_item:

            self.fitInView(
                self.book_item,
                Qt.KeepAspectRatio,
            )

    # ----------------------------------------------------

    def wheelEvent(self, event):

        if self.book_item is None:
            return

        if event.angleDelta().y() > 0:

            if self._zoom >= self.MAX_ZOOM:
                return

            factor = 1.15
            self._zoom += 1

        else:

            if self._zoom <= self.MIN_ZOOM:
                return

            factor = 1 / 1.15
            self._zoom -= 1

        self.scale(factor, factor)

    # ====================================================
    # Поворот
    # ====================================================

    def rotate_left(self, step=0.25):

        if self.book_item:

            self.book_item.rotate(-step)

    # ----------------------------------------------------

    def rotate_right(self, step=0.25):

        if self.book_item:

            self.book_item.rotate(step)

    # ----------------------------------------------------

    def rotate_left_big(self):

        self.rotate_left(1)

    # ----------------------------------------------------

    def rotate_right_big(self):

        self.rotate_right(1)

    # ----------------------------------------------------

    def reset_rotation(self):

        if self.book_item:

            self.book_item.reset_rotation()

    # ----------------------------------------------------

    def current_rotation(self):

        if self.book is None:
            return 0

        return self.book.state.rotation

    # ====================================================
    # Perspective
    # ====================================================

    def enable_perspective(self):

        if self.book_item is None:
            return

        self.book_item.enable_perspective()

        self.perspective_mode = True

    # ----------------------------------------------------

    def disable_perspective(self):

        if self.book_item is None:
            return

        self.book_item.disable_perspective()

        self.perspective_mode = False

    # ----------------------------------------------------

    def toggle_perspective(self):

        if self.perspective_mode:
            self.disable_perspective()
        else:
            self.enable_perspective()

    # ====================================================
    # Grid
    # ====================================================

    def show_grid(self):

        self.grid_visible = True

        self.viewport().update()

    # ----------------------------------------------------

    def hide_grid(self):

        self.grid_visible = False

        self.viewport().update()

    # ====================================================
    # Guides
    # ====================================================

    def show_guides(self):

        self.guides_visible = True

    # ----------------------------------------------------

    def hide_guides(self):

        self.guides_visible = False

    # ====================================================
    # Обновление
    # ====================================================

    def refresh(self):

        if self.book_item:

            self.book_item.update_transform()

        self.viewport().update()

    # ====================================================
    # Горячие клавиши
    # ====================================================

    def keyPressEvent(self, event):

        key = event.key()

        if key == Qt.Key_Q:

            self.rotate_left()

            event.accept()
            return

        if key == Qt.Key_E:

            self.rotate_right()

            event.accept()
            return

        if key == Qt.Key_R:

            self.reset_rotation()

            event.accept()
            return

        if key == Qt.Key_P:

            self.toggle_perspective()

            event.accept()
            return

        if key == Qt.Key_G:

            self.grid_visible = not self.grid_visible

            self.viewport().update()

            event.accept()
            return

        super().keyPressEvent(event)

    # ====================================================
    # Рисование сетки
    # ====================================================

    def drawForeground(self, painter, rect):

        super().drawForeground(painter, rect)

        if not self.grid_visible:
            return

        pen = QPen(Qt.gray)
        pen.setWidthF(0)

        painter.setPen(pen)

        step = 50

        left = int(rect.left()) // step * step
        right = int(rect.right()) + step

        top = int(rect.top()) // step * step
        bottom = int(rect.bottom()) + step

        x = left

        while x <= right:
            painter.drawLine(QLineF(x, top, x, bottom))
            x += step

        y = top

        while y <= bottom:
            painter.drawLine(QLineF(left, y, right, y))
            y += step