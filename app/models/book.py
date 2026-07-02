from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from app.core.history.history_manager import HistoryManager
from app.models.book_state import BookState


@dataclass
class Book:
    """
    Модель книги.

    Хранит:
    - путь к изображению;
    - размеры изображения;
    - состояние обработки (BookState).

    Само изображение здесь не хранится.
    Его загружает GeometryEngine.
    """

    # ---------------------------------
    # Файл
    # ---------------------------------

    filename: Path

    # ---------------------------------
    # Размеры изображения
    # ---------------------------------

    width: int = 0
    height: int = 0

    # ---------------------------------
    # Результат автодетекции
    # ---------------------------------

    detected: bool = False

    detected_corners: list[tuple[float, float]] | None = None

    # ---------------------------------
    # Состояние обработки
    # ---------------------------------

    state: BookState = field(default_factory=BookState)

    # ---------------------------------
    # История изменений
    # ---------------------------------

    history: HistoryManager = field(
        default_factory=HistoryManager,
        init=False,
        repr=False,
    )

    # ---------------------------------
    # Инициализация
    # ---------------------------------

    def __post_init__(self):

        # Начальное состояние книги
        self.history.push(self.state)

    # ---------------------------------
    # Свойства
    # ---------------------------------

    @property
    def name(self) -> str:
        """Имя файла."""
        return self.filename.name

    @property
    def stem(self) -> str:
        """Имя без расширения."""
        return self.filename.stem

    @property
    def suffix(self) -> str:
        """Расширение файла."""
        return self.filename.suffix.lower()

    @property
    def size(self) -> tuple[int, int]:
        """Размер изображения."""
        return self.width, self.height

    # ---------------------------------

    def set_size(self, width: int, height: int):

        self.width = width
        self.height = height

    # ---------------------------------
    # Автоматическое определение книги
    # ---------------------------------

    def set_detected_corners(
        self,
        corners: list[tuple[float, float]] | None,
    ):

        self.detected_corners = corners
        self.detected = corners is not None

    # ---------------------------------

    def clear_detected_corners(self):

        self.detected = False
        self.detected_corners = None

    # ---------------------------------
    # История
    # ---------------------------------

    def save_state(self):

        self.history.push(self.state)

    # ---------------------------------

    def undo(self):

        state = self.history.undo(self.state)

        if state is not None:
            self.state = state
            return True

        return False

    # ---------------------------------

    def redo(self):

        state = self.history.redo(self.state)

        if state is not None:
            self.state = state
            return True

        return False

    # ---------------------------------

    def reset(self):
        """Сбросить все изменения."""

        self.save_state()
        self.state.reset()

    # ---------------------------------

    def rotate(self, angle: float):
        """Повернуть книгу."""

        self.save_state()
        self.state.rotate(angle)

    # ---------------------------------

    def reset_rotation(self):
        """Сбросить поворот."""

        self.save_state()
        self.state.reset_rotation()

    # ---------------------------------

    def __str__(self):

        return (
            f"Book("
            f"name='{self.name}', "
            f"size={self.width}x{self.height}, "
            f"rotation={self.state.rotation:.2f}°, "
            f"detected={self.detected}"
            f")"
        )