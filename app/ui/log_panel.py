from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit


class LogPanel(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Журнал"))

        self.text = QTextEdit()
        self.text.setReadOnly(True)

        layout.addWidget(self.text)

        self.write("BookCover Studio 2.0 запущен.")

    def write(self, message):
        self.text.append(message)