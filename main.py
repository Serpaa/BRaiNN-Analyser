import pyqtgraph as pg
from PySide6.QtCore import Qt, QFile
from PySide6.QtWidgets import QApplication, QFileDialog
from PySide6.QtUiTools import QUiLoader
from gui.widgets import initWidgets

app = QApplication()
loader = QUiLoader()

# Load custom widgets
loader.registerCustomWidget(pg.PlotWidget)

# Set default colour scheme to light
app.styleHints().setColorScheme(Qt.ColorScheme.Light)
pg.setConfigOption("background", "white")
pg.setConfigOption("foreground", "black")

file = QFile("gui/mainWindow.ui")
file.open(QFile.ReadOnly)

window = loader.load(file)
file.close()

initWidgets(window)
window.show()
app.exec()