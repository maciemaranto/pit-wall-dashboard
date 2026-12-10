import sys
import pandas as pd
from PySide6.QtWidgets import QApplication, QMainWindow
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


data = pd.read_csv("data/sample.csv")

app = QApplication(sys.argv)

fig = Figure()
speed_ax, throttle_ax, brake_ax = fig.subplots(3, 1, sharex=True)

speed_ax.plot(data["time_s"], data["speed_kph"])
speed_ax.set_ylabel("Speed (km/h)")

throttle_ax.plot(data["time_s"], data["throttle_pct"])
throttle_ax.set_ylabel("Throttle (%)")

brake_ax.step(data["time_s"], data["brake"], where="post")
brake_ax.set_ylabel("Brake")
brake_ax.set_xlabel("Time (s)")

fig.suptitle("Lap Telemetry")

window = QMainWindow()
window.setWindowTitle("Pit Wall Dashboard")
window.setCentralWidget(FigureCanvasQTAgg(fig))
window.resize(1000, 700)
window.show()

sys.exit(app.exec())