from PySide6.QtCore import QPointF, QRectF
from PySide6.QtGui import QColor, QPen
from PySide6.QtWidgets import QGraphicsItem

from app.ui.perspective_handle import PerspectiveHandle


class PerspectiveOverlay(QGraphicsItem):
    """
    Редактор перспективы.
    """

    def __init__(self, rect, changed_callback=None):
        super().__init__()

        self.changed_callback = changed_callback

        self.handles = [

            PerspectiveHandle(
                rect.left(),
                rect.top(),
                self.points_changed,
                self,
            ),

            PerspectiveHandle(
                rect.right(),
                rect.top(),
                self.points_changed,
                self,
            ),

            PerspectiveHandle(
                rect.right(),
                rect.bottom(),
                self.points_changed,
                self,
            ),

            PerspectiveHandle(
                rect.left(),
                rect.bottom(),
                self.points_changed,
                self,
            ),
        ]

        self.setZValue(1000)

    # ---------------------------------------------------------

    def boundingRect(self):

        return self.childrenBoundingRect().adjusted(
            -40,
            -40,
            40,
            40,
        )

    # ---------------------------------------------------------

    def paint(self, painter, option, widget):

        pen = QPen(QColor(0, 255, 0))
        pen.setWidth(2)

        painter.setPen(pen)

        pts = [h.pos() for h in self.handles]

        painter.drawLine(pts[0], pts[1])
        painter.drawLine(pts[1], pts[2])
        painter.drawLine(pts[2], pts[3])
        painter.drawLine(pts[3], pts[0])

    # ---------------------------------------------------------

    def points(self):

        return [
            (
                p.x(),
                p.y(),
            )
            for p in [h.pos() for h in self.handles]
        ]

    # ---------------------------------------------------------

    def set_points(self, points):

        for handle, pt in zip(self.handles, points):

            handle.setPos(
                QPointF(
                    pt[0],
                    pt[1],
                )
            )

        self.update()

    # ---------------------------------------------------------

    def points_changed(self):

        self.prepareGeometryChange()

        self.update()

        if self.changed_callback:

            self.changed_callback(
                self.points()
            )