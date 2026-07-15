from pathlib import Path

from app.core.image.background_remover import BackgroundRemover
from app.core.image.geometry_engine import GeometryEngine
from app.core.image.export_engine import ExportEngine

from PySide6.QtCore import Qt
from PySide6.QtGui import QShortcut, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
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
        btn_start.clicked.connect(self.process_folder)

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

    def start_processing(self):

        row = self.book_list.currentRow()

        if row < 0:
            QMessageBox.information(
                self,
                "BookCoverStudio",
                "Выберите книгу."
            )
            return

        if self.viewer.book is None:
            QMessageBox.warning(
                self,
                "BookCoverStudio",
                "Книга не загружена."
            )
            return

        book = self.viewer.book

        image = GeometryEngine().render(book)

        if image is not None:
            BackgroundRemover.save_debug(
                image,
                self.current_folder / "debug",
            )

        exporter = ExportEngine()

        stem = Path(book.filename).stem

        square_name = self.current_folder / f"{stem}F.png"

        portrait_name = self.current_folder / f"{stem}_3x4.jpg"

        ok = exporter.export(
            book,
            square_name,
            portrait_name,
        )

        if ok:
            QMessageBox.information(
                self,
                "BookCoverStudio",
                f"Экспорт завершён.\n\n"
                f"{square_name.name}\n"
                f"{portrait_name.name}"
            )
        else:
            QMessageBox.warning(
                self,
                "BookCoverStudio",
                "Ошибка экспорта."
            )
     
     
     # -----------------------------------------------------

    def process_folder(self):

        if self.current_folder is None:
            return

        total = self.book_list.count()

        if total == 0:
            return

        ok_count = 0
        err_count = 0
        errors = []

        exporter = ExportEngine()

        for row in range(total):

            self.book_list.setCurrentRow(row)

            QApplication.processEvents()

            if self.viewer.book is None:
                err_count += 1
                continue

            book = self.viewer.book

            try:

                stem = Path(book.filename).stem

                square_folder = (
                    self.current_folder /
                    "output_square"
                )

                portrait_folder = (
                    self.current_folder /
                    "output_3x4"
                )

                square_folder.mkdir(
                    exist_ok=True
                )

                portrait_folder.mkdir(
                    exist_ok=True
                )

                square_name = (
                    square_folder /
                    f"{stem}F.png"
                )

                portrait_name = (
                    portrait_folder /
                    f"{stem}_3x4.jpg"
                )

                ok = exporter.export(
                    book,
                    square_name,
                    portrait_name,
                )

                if ok:
                    ok_count += 1
                else:
                    err_count += 1
                    errors.append(book.filename)

            except Exception as e:

                print(e)

                err_count += 1

                errors.append(
                    f"{book.filename} : {e}"
                )

        if errors:

            with open(
                self.current_folder / "errors.txt",
                "w",
                encoding="utf-8",
            ) as f:

                for line in errors:
                    f.write(line + "\n")

        QMessageBox.information(
            self,
            "Готово",
            f"Обработано: {ok_count}\n"
            f"Ошибок: {err_count}"
        )
     
     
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