from app.core.file_utils import find_images


class Processor:

    def scan_folder(self, folder):

        images = find_images(folder)

        return images