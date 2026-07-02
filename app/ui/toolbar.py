from PySide6.QtCore import Signal
from PySide6.QtWidgets import QPushButton, QToolBar


class MainToolBar(QToolBar):
    """
    Главная панель инструментов BookCoverStudio.
    """

    openClicked = Signal()

    startClicked = Signal()
    pauseClicked = Signal()
    stopClicked = Signal()
    continueClicked = Signal()

    rotateLeft025 = Signal()
    rotateRight025 = Signal()

    rotateLeft1 = Signal()
    rotateRight1 = Signal()

    resetRotation = Signal()

    def __init__(self, parent=None):
        super().__init__("Главная", parent)

        self.setMovable(False)

        self.build_ui()

    # -------------------------------------------------

    def build_ui(self):

        # ---------- Открыть ----------

        self.btnOpen = QPushButton("📂")
        self.btnOpen.setToolTip("Открыть папку")

        self.addWidget(self.btnOpen)

        self.addSeparator()

        # ---------- Пакетная обработка ----------

        self.btnStart = QPushButton("▶")
        self.btnStart.setToolTip("Старт")

        self.btnPause = QPushButton("⏸")
        self.btnPause.setToolTip("Пауза")

        self.btnStop = QPushButton("■")
        self.btnStop.setToolTip("Стоп")

        self.btnContinue = QPushButton("▶▶")
        self.btnContinue.setToolTip("Продолжить")

        self.addWidget(self.btnStart)
        self.addWidget(self.btnPause)
        self.addWidget(self.btnStop)
        self.addWidget(self.btnContinue)

        self.addSeparator()

        # ---------- Поворот ----------

        self.btnRotateLeft1 = QPushButton("↺1°")
        self.btnRotateLeft025 = QPushButton("↺0.25°")
        self.btnReset = QPushButton("0°")
        self.btnRotateRight025 = QPushButton("↻0.25°")
        self.btnRotateRight1 = QPushButton("↻1°")

        self.addWidget(self.btnRotateLeft1)
        self.addWidget(self.btnRotateLeft025)
        self.addWidget(self.btnReset)
        self.addWidget(self.btnRotateRight025)
        self.addWidget(self.btnRotateRight1)

        # ---------- Сигналы ----------

        self.btnOpen.clicked.connect(self.openClicked)

        self.btnStart.clicked.connect(self.startClicked)
        self.btnPause.clicked.connect(self.pauseClicked)
        self.btnStop.clicked.connect(self.stopClicked)
        self.btnContinue.clicked.connect(self.continueClicked)

        self.btnRotateLeft025.clicked.connect(self.rotateLeft025)
        self.btnRotateRight025.clicked.connect(self.rotateRight025)

        self.btnRotateLeft1.clicked.connect(self.rotateLeft1)
        self.btnRotateRight1.clicked.connect(self.rotateRight1)

        self.btnReset.clicked.connect(self.resetRotation)

    # -------------------------------------------------

    def enable_processing(self, enabled: bool):

        self.btnStart.setEnabled(enabled)
        self.btnPause.setEnabled(enabled)
        self.btnStop.setEnabled(enabled)
        self.btnContinue.setEnabled(enabled)

    # -------------------------------------------------

    def enable_rotation(self, enabled: bool):

        self.btnRotateLeft1.setEnabled(enabled)
        self.btnRotateLeft025.setEnabled(enabled)
        self.btnRotateRight025.setEnabled(enabled)
        self.btnRotateRight1.setEnabled(enabled)
        self.btnReset.setEnabled(enabled)