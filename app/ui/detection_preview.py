from PySide6.QtCore import QPointF, QRectF
from PySide6.QtGui import QColor, QPainterPath, QPen
from PySide6.QtWidgets import (
    QGraphicsPathItem,
)


class DetectionPreview(QGraphicsPathItem):
    """
    Отображает найденный контур книги.

    Пока используется только для предварительного
    просмотра результата BookDetector.

    В дальнейшем сможет использоваться для:

    - Auto Detect
    - Manual Selection
    - Export Area
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self.points = []

        self.setZValue(900)

        pen = QPen(QColor(0, 255, 0))
        pen.setWidth(2)

        self.setPen(pen)

    # ---------------------------------------------------------

    def clear_points(self):

        self.points = []

        self.setPath(QPainterPath())

    # ---------------------------------------------------------

    def set_points(self, points):

        self.points = points

        if len(points) != 4:
            self.clear_points()
            return

        path = QPainterPath()

        path.moveTo(QPointF(*points[0]))

        path.lineTo(QPointF(*points[1]))
        path.lineTo(QPointF(*points[2]))
        path.lineTo(QPointF(*points[3]))
        path.closeSubpath()

        self.setPath(path)

    # ---------------------------------------------------------

    def has_points(self):

        return len(self.points) == 4

    # ---------------------------------------------------------

    def boundingRect(self):

        if not self.points:
            return QRectF()

        xs = [p[0] for p in self.points]
        ys = [p[1] for p in self.points]

        return QRectF(
            min(xs),
            min(ys),
            max(xs) - min(xs),
            max(ys) - min(ys),
        )