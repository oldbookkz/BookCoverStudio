from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar


class ProgressPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.label = QLabel("Готов к работе")
        layout.addWidget(self.label)

        self.progress = QProgressBar()
        self.progress.setMinimum(0)
        self.progress.setMaximum(100)
        self.progress.setValue(0)

        layout.addWidget(self.progress)