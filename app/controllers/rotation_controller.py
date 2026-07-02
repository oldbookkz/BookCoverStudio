from PySide6.QtCore import Qt


class RotationController:
    """
    Управляет поворотом книги.
    """

    def __init__(self, viewer):
        self.viewer = viewer

    # --------------------------------------------

    def rotate_left_small(self):
        self.viewer.rotate_left(0.25)

    def rotate_right_small(self):
        self.viewer.rotate_right(0.25)

    # --------------------------------------------

    def rotate_left_big(self):
        self.viewer.rotate_left(1.0)

    def rotate_right_big(self):
        self.viewer.rotate_right(1.0)

    # --------------------------------------------

    def reset_rotation(self):
        self.viewer.reset_rotation()

    # --------------------------------------------

    def key_press(self, event):

        key = event.key()

        if key == Qt.Key_Q:
            self.rotate_left_small()
            return True

        if key == Qt.Key_E:
            self.rotate_right_small()
            return True

        if key == Qt.Key_R:
            self.reset_rotation()
            return True

        if key == Qt.Key_A:
            self.viewer.parent().book_list.setCurrentRow(
                max(
                    0,
                    self.viewer.parent().book_list.currentRow() - 1
                )
            )
            return True

        if key == Qt.Key_D:
            count = self.viewer.parent().book_list.count()

            self.viewer.parent().book_list.setCurrentRow(
                min(
                    count - 1,
                    self.viewer.parent().book_list.currentRow() + 1
                )
            )
            return True

        return False