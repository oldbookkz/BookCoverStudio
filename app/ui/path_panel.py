from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
    QLabel,
    QLineEdit,
    QPushButton,
)


class PathPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QGridLayout(self)

        layout.addWidget(QLabel("Исходная папка"), 0, 0)
        self.input_edit = QLineEdit()
        layout.addWidget(self.input_edit, 0, 1)
        self.input_button = QPushButton("...")
        layout.addWidget(self.input_button, 0, 2)

        layout.addWidget(QLabel("Квадрат 2000×2000"), 1, 0)
        self.square_edit = QLineEdit("output_square")
        layout.addWidget(self.square_edit, 1, 1)
        self.square_button = QPushButton("...")
        layout.addWidget(self.square_button, 1, 2)

        layout.addWidget(QLabel("Ozon 3×4"), 2, 0)
        self.ozon_edit = QLineEdit("output_3x4")
        layout.addWidget(self.ozon_edit, 2, 1)
        self.ozon_button = QPushButton("...")
        layout.addWidget(self.ozon_button, 2, 2)