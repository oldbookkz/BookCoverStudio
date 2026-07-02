from PySide6.QtWidgets import QWidget, QHBoxLayout, QPushButton


class ButtonsPanel(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.start_button = QPushButton("▶ Обработать")
        self.stop_button = QPushButton("■ Стоп")

        self.stop_button.setEnabled(False)

        layout.addWidget(self.start_button)
        layout.addStretch()
        layout.addWidget(self.stop_button)