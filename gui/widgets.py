import numpy as np
import pyqtgraph as pg
from PySide6.QtWidgets import QWidget, QFileDialog

def initWidgets(window: QWidget):
    # Spectrogram
    window.plotSpectrogram.setLabel("bottom", "Time", units="s")
    window.plotSpectrogram.setLabel("left", "Frequency", units="Hz")

    # Wave Import Button
    window.pushButtonImport.clicked.connect(lambda: importWave(window))

def plotSpectrogram(window: QWidget):
    x = np.linspace(0, 2 * np.pi, 500)
    y = np.sin(x)
    window.plotSpectrogram.plot(x, y, pen=pg.mkPen("r", width=2))

def importWave(window: QWidget):
    fileName = QFileDialog.getOpenFileName(
        window, "Import Audio File", "", "Waveform Audio Files (*.wav *.wave)")

    if fileName:
        print(fileName)