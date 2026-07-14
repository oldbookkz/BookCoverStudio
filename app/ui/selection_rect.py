from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QBrush, QPen, QColor
from PySide6.QtWidgets import (
    QGraphicsRectItem,
    QGraphicsItem,
)


class SelectionRect(QGraphicsRectItem):
    """
    Интерактивная рамка выделения книги.
    Пока только перемещение и изменение размеров Qt.
    """

    def __init__(self):
        super().__init__()

        self.setPen(
            QPen(
                QColor(0, 170, 255),
                2,
                Qt.DashLine,
            )
        )

        self.setBrush(
            QBrush(
                QColor(0, 170, 255, 20)
            )
        )

        self.setZValue(1000)

        self.setFlags(
            QGraphicsItem.ItemIsSelectable
            | QGraphicsItem.ItemIsMovable
            | QGraphicsItem.ItemSendsGeometryChanges
        )

        self.hide()

    # -----------------------------------------------------

    def set_rect(self, rect: QRectF):

        self.setRect(rect)
        self.show()

    # -----------------------------------------------------

    def clear(self):

        self.hide()

    # -----------------------------------------------------

    def get_rect(self):

        return self.sceneBoundingRect()