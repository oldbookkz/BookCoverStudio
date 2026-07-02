from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QShortcut, QKeySequence
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTextEdit,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from app.ui.book_list import BookList
from app.ui.image_view import ImageView


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("BookCoverStudio 2.0")
        self.resize(1700, 950)

        self.current_folder = None

        self.build_toolbar()
        self.build_ui()
        self.create_shortcuts()

    # -----------------------------------------------------

    def build_toolbar(self):

        toolbar = QToolBar("Главная")

        self.addToolBar(toolbar)

        btn_open = QPushButton("📂 Открыть папку")
        btn_start = QPushButton("▶ Старт")
        btn_pause = QPushButton("⏸ Пауза")
        btn_stop = QPushButton("■ Стоп")
        btn_continue = QPushButton("▶ Продолжить")

        toolbar.addWidget(btn_open)
        toolbar.addSeparator()

        toolbar.addWidget(btn_start)
        toolbar.addWidget(btn_pause)
        toolbar.addWidget(btn_stop)
        toolbar.addWidget(btn_continue)

        btn_open.clicked.connect(self.open_folder)

    # -----------------------------------------------------

    def build_ui(self):

        root = QWidget()
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)

        splitter = QSplitter()

        layout.addWidget(splitter)

        # -----------------------------
        # Левая панель
        # -----------------------------

        self.book_list = BookList()

        splitter.addWidget(self.book_list)

        # -----------------------------
        # Центр
        # -----------------------------

        self.viewer = ImageView()

        splitter.addWidget(self.viewer)

        # -----------------------------
        # Правая панель
        # -----------------------------

        right = QWidget()

        right_layout = QVBoxLayout(right)

        title = QLabel("Свойства книги")

        title.setAlignment(Qt.AlignCenter)

        right_layout.addWidget(title)

        self.properties = QTextEdit()

        self.properties.setReadOnly(True)

        self.properties.setPlainText(
            "Здесь будут:\n\n"
            "• Поворот\n"
            "• Перспектива\n"
            "• Масштаб\n"
            "• Тень\n"
            "• Экспорт\n"
        )

        right_layout.addWidget(self.properties)

        splitter.addWidget(right)

        splitter.setSizes([250, 1100, 300])

        self.statusBar().showMessage("Готов.")

        self.book_list.currentRowChanged.connect(
            self.book_selected
        )

    # -----------------------------------------------------

    def open_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Выберите папку с книгами"
        )

        if not folder:
            return

        self.current_folder = Path(folder)

        self.book_list.clear_books()

        # -----------------------------------------
        # Поиск изображений без дубликатов
        # -----------------------------------------

        files = {}

        for ext in ("*.jpg", "*.jpeg", "*.png", "*.tif", "*.tiff"):

            for f in self.current_folder.glob(ext):
                files[f.resolve()] = f

        files = sorted(files.values())

        # -----------------------------------------

        if not files:

            QMessageBox.information(
                self,
                "Нет изображений",
                "В выбранной папке изображения не найдены."
            )

            return

        for f in files:
            self.book_list.add_book(f.name)

        self.statusBar().showMessage(
            f"Найдено изображений: {len(files)}"
        )

    # -----------------------------------------------------

    def book_selected(self, row):

        if row < 0:
            return

        if self.current_folder is None:
            return

        item = self.book_list.item(row)

        filename = item.data(Qt.UserRole)

        full = self.current_folder / filename

        self.viewer.load_image(str(full))

        self.viewer.setFocus()

        self.book_list.mark_current(row)

        self.statusBar().showMessage(filename)

    # -----------------------------------------------------

    def next_book(self):

        row = self.book_list.currentRow()

        if row < self.book_list.count() - 1:
            self.book_list.setCurrentRow(row + 1)

    # -----------------------------------------------------

    def previous_book(self):

        row = self.book_list.currentRow()

        if row > 0:
            self.book_list.setCurrentRow(row - 1)

    # -----------------------------------------------------

    def create_shortcuts(self):

        QShortcut(
            QKeySequence("Q"),
            self,
            activated=lambda: self.viewer.rotate_left(),
        )

        QShortcut(
            QKeySequence("E"),
            self,
            activated=lambda: self.viewer.rotate_right(),
        )

        QShortcut(
            QKeySequence("R"),
            self,
            activated=self.viewer.reset_rotation,
        )

        QShortcut(
            QKeySequence("P"),
            self,
            activated=self.viewer.toggle_perspective,
        )

        QShortcut(
            QKeySequence(Qt.Key_Down),
            self,
            activated=self.next_book,
        )

        QShortcut(
            QKeySequence(Qt.Key_Up),
            self,
            activated=self.previous_book,
        )