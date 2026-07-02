class ViewerController:
    """
    Управляет отображением книги.
    """

    def __init__(self, viewer):
        self.viewer = viewer

    # -----------------------------------------

    def load(self, filename):

        return self.viewer.load_image(filename)

    # -----------------------------------------

    def rotate_left(self):

        self.viewer.rotate_left(0.25)

    def rotate_right(self):

        self.viewer.rotate_right(0.25)

    # -----------------------------------------

    def rotate_left_big(self):

        self.viewer.rotate_left(1.0)

    def rotate_right_big(self):

        self.viewer.rotate_right(1.0)

    # -----------------------------------------

    def reset_rotation(self):

        self.viewer.reset_rotation()

    # -----------------------------------------

    def current_rotation(self):

        return self.viewer.current_rotation()

    # -----------------------------------------

    def refresh(self):

        self.viewer.refresh()