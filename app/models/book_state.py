from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple


Point = Tuple[float, float]


@dataclass
class BookState:
    """
    Полное состояние книги.

    Оригинальное изображение никогда
    не изменяется.

    Меняются только параметры.
    """

    # -----------------------------
    # Геометрия
    # -----------------------------

    rotation: float = 0.0

    perspective: List[Point] = field(default_factory=list)

    crop: List[Point] = field(default_factory=list)

    # -----------------------------
    # Смещение
    # -----------------------------

    offset_x: float = 0.0
    offset_y: float = 0.0

    scale: float = 1.0

    # -----------------------------
    # Экспорт
    # -----------------------------

    background_color: str = "white"

    shadow_enabled: bool = False

    shadow_size: int = 12

    shadow_opacity: float = 0.35

    # -----------------------------
    # Состояние
    # -----------------------------

    processed: bool = False

    accepted: bool = False

    warning: bool = False

    quality_score: float = 100.0

    # -----------------------------
    # Служебные функции
    # -----------------------------

    def reset_rotation(self):

        self.rotation = 0.0

    def rotate(self, angle: float):

        self.rotation += angle

    def reset_perspective(self):

        self.perspective.clear()

    def has_perspective(self) -> bool:

        return len(self.perspective) == 4

    def reset(self):

        self.rotation = 0.0

        self.perspective.clear()

        self.crop.clear()

        self.offset_x = 0.0
        self.offset_y = 0.0

        self.scale = 1.0

        self.processed = False
        self.accepted = False
        self.warning = False

        self.quality_score = 100.0