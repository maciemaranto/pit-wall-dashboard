import sys
import pandas as pd
import sqlite3
from PySide6.QtWidgets import QApplication, QMainWindow
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


csv_data = pd.read_csv("data/sample.csv")

connection = sqlite3.connect("telemetry.db")
csv_data.to_sql("telemetry", connection, if_exists="replace", index=False)

query = """
SELECT time_s, speed_kph, throttle_pct, brake
FROM telemetry
ORDER BY time_s
"""

data = pd.read_sql_query(query, connection)
connection.close()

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