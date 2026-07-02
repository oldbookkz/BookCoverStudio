from PySide6.QtWidgets import (
    QWidget,
    QFormLayout,
    QLabel,
    QPushButton,
    QGroupBox,
    QVBoxLayout,
)


class PropertiesPanel(QWidget):
    """
    Правая панель свойств книги.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self.build_ui()

    def build_ui(self):

        layout = QVBoxLayout(self)

        info_group = QGroupBox("Информация")

        form = QFormLayout()

        self.lblFile = QLabel("-")
        self.lblSize = QLabel("-")
        self.lblRotation = QLabel("0.00°")
        self.lblStatus = QLabel("Не обработана")

        form.addRow("Файл:", self.lblFile)
        form.addRow("Размер:", self.lblSize)
        form.addRow("Поворот:", self.lblRotation)
        form.addRow("Статус:", self.lblStatus)

        info_group.setLayout(form)

        layout.addWidget(info_group)

        self.btnAccept = QPushButton("✓ Принять")

        self.btnReset = QPushButton("↺ Сбросить")

        layout.addWidget(self.btnAccept)
        layout.addWidget(self.btnReset)

        layout.addStretch()

    # ------------------------------------------------

    def set_book(self, book):

        if book is None:

            self.lblFile.setText("-")
            self.lblSize.setText("-")
            self.lblRotation.setText("0.00°")
            self.lblStatus.setText("-")

            return

        self.lblFile.setText(book.filename.name)

        self.lblSize.setText(
            f"{book.width} × {book.height}"
        )

        self.lblRotation.setText(
            f"{book.rotation:.2f}°"
        )

        if book.accepted:
            self.lblStatus.setText("Принята")

        elif book.warning:
            self.lblStatus.setText("Требует проверки")

        elif book.processed:
            self.lblStatus.setText("Обработана")

        else:
            self.lblStatus.setText("Не обработана")