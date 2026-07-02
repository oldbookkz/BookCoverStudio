from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMessageBox


class FileController:
    """
    Работа с файлами и папками.
    """

    IMAGE_EXTENSIONS = (
        "*.jpg",
        "*.jpeg",
        "*.png",
        "*.tif",
        "*.tiff",
    )

    def __init__(self, window):

        self.window = window

    # -------------------------------------------------

    def open_folder(self):

        folder = QFileDialog.getExistingDirectory(
            self.window,
            "Выберите папку с книгами"
        )

        if not folder:
            return

        self.window.current_folder = Path(folder)

        self.window.book_list.clear_books()

        files = []

        for ext in self.IMAGE_EXTENSIONS:

            files.extend(
                self.window.current_folder.glob(ext)
            )

            files.extend(
                self.window.current_folder.glob(ext.upper())
            )

        files = sorted(files)

        if not files:

            QMessageBox.information(
                self.window,
                "Нет изображений",
                "В выбранной папке изображения не найдены."
            )

            return

        for file in files:

            self.window.book_list.add_book(file.name)

        self.window.statusBar().showMessage(
            f"Найдено изображений: {len(files)}"
        )