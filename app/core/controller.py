from app.core.processor import Processor


class Controller:

    def __init__(self, window):
        self.window = window
        self.processor = Processor()

    def start(self):

        folder = self.window.path_panel.input_edit.text().strip()

        if not folder:
            self.window.log_panel.write("Не выбрана папка с изображениями.")
            return

        images = self.processor.scan_folder(folder)

        self.window.log_panel.write(
            f"Найдено изображений: {len(images)}"
        )

        self.window.progress_panel.progress.setValue(100)