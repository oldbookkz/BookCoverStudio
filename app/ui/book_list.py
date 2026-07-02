from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QListWidget, QListWidgetItem


class BookList(QListWidget):
    """
    Список книг для пакетной обработки.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setAlternatingRowColors(True)
        self.setSelectionMode(QListWidget.SingleSelection)

    # -------------------------------------------------

    def clear_books(self):
        self.clear()

    # -------------------------------------------------

    def add_book(self, filename):

        item = QListWidgetItem(filename)

        item.setData(Qt.UserRole, filename)

        self.addItem(item)

    # -------------------------------------------------

    def mark_done(self, row):

        item = self.item(row)

        if item is None:
            return

        item.setText("✓ " + item.data(Qt.UserRole))
        item.setForeground(QColor(0, 150, 0))

    # -------------------------------------------------

    def mark_warning(self, row):

        item = self.item(row)

        if item is None:
            return

        item.setText("⚠ " + item.data(Qt.UserRole))
        item.setForeground(QColor(220, 130, 0))

    # -------------------------------------------------

    def mark_current(self, row):
        """
        Текущая книга выделяется стандартным
        механизмом Qt. Текст элемента
        не изменяется.
        """

        if row < 0:
            return

        self.setCurrentRow(row)