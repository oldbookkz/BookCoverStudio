from pathlib import Path

import cv2


class DebugPipeline:
    """
    Сохранение промежуточных этапов обработки.
    """

    ENABLED = True

    ROOT = Path("input") / "debug"

    @classmethod
    def save(cls, filename, image):

        if not cls.ENABLED:
            return

        if image is None:
            return

        cls.ROOT.mkdir(
            parents=True,
            exist_ok=True,
        )

        path = cls.ROOT / filename

        cv2.imwrite(
            str(path),
            image,
        )