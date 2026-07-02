from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QBrush, QPen
from PySide6.QtWidgets import QGraphicsEllipseItem


class PerspectiveHandle(QGraphicsEllipseItem):
    """
    Перетаскиваемый угол перспективы.
    """

    # Видимый размер точки
    SIZE = 16

    # Размер области захвата мышью
    HIT_SIZE = 24

    def __init__(self, x, y, callback=None, parent=None):
        super().__init__(
            -self.SIZE / 2,
            -self.SIZE / 2,
            self.SIZE,
            self.SIZE,
            parent,
        )

        self.callback = callback

        self.setPos(x, y)

        self.setBrush(QBrush(QColor(255, 70, 70)))
        self.setPen(QPen(QColor(255, 255, 255), 2))

        self.setFlag(
            QGraphicsEllipseItem.ItemIsMovable,
            True,
        )

        self.setFlag(
            QGraphicsEllipseItem.ItemSendsGeometryChanges,
            True,
        )

        self.setFlag(
            QGraphicsEllipseItem.ItemIsSelectable,
            True,
        )

        # Вместо "лапы" используем обычную стрелку
        self.setCursor(Qt.ArrowCursor)

        self.setZValue(1000)

    # ---------------------------------------------------------

    def boundingRect(self):

        return QRectF(
            -self.HIT_SIZE / 2,
            -self.HIT_SIZE / 2,
            self.HIT_SIZE,
            self.HIT_SIZE,
        )

    # ---------------------------------------------------------

    def shape(self):

        from PySide6.QtGui import QPainterPath

        path = QPainterPath()

        # Большая невидимая область захвата
        path.addEllipse(
            QRectF(
                -self.HIT_SIZE / 2,
                -self.HIT_SIZE / 2,
                self.HIT_SIZE,
                self.HIT_SIZE,
            )
        )

        return path

    # ---------------------------------------------------------

    def paint(self, painter, option, widget=None):

        painter.setRenderHint(painter.RenderHint.Antialiasing)

        painter.setPen(QPen(QColor(255, 255, 255), 2))
        painter.setBrush(QBrush(QColor(255, 70, 70)))

        painter.drawEllipse(
            QRectF(
                -self.SIZE / 2,
                -self.SIZE / 2,
                self.SIZE,
                self.SIZE,
            )
        )

    # ---------------------------------------------------------

    def itemChange(self, change, value):

        if change == QGraphicsEllipseItem.ItemPositionHasChanged:

            if self.callback:
                self.callback()

        return super().itemChange(change, value)

    # ---------------------------------------------------------

    def mousePressEvent(self, event):

        super().mousePressEvent(event)

    # ---------------------------------------------------------

    def mouseReleaseEvent(self, event):

        super().mouseReleaseEvent(event)