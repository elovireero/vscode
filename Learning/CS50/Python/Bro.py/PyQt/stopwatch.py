import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QScrollArea
from PyQt6.QtCore import QTimer, QTime, Qt


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stopwatch")    

        # initial time
        self.time = QTime(0, 0, 0, 0)
        self.lap_count = 0

        # widgets
        self.time_label = QLabel("00:00:00.00", self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.lap_button = QPushButton("Lap", self)

        # layout for laps
        self.lap_layout = QVBoxLayout()

        # scroll area for laps
        self.lap_area = QScrollArea()
        self.lap_area.setWidgetResizable(True)
        lap_container = QWidget()
        lap_container.setLayout(self.lap_layout)
        self.lap_area.setWidget(lap_container)

        # timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)

        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)

        # buttons row
        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)
        hbox.addWidget(self.lap_button)
        vbox.addLayout(hbox)

        # add lap area
        vbox.addWidget(self.lap_area)

        self.setLayout(vbox)
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # object names for styling
        self.start_button.setObjectName("button1")
        self.stop_button.setObjectName("button2")
        self.reset_button.setObjectName("button3")
        self.lap_button.setObjectName("button4")

        self.setStyleSheet("""
            QPushButton {
                font-size: 30px;
                font-family: 'Distant Galaxy';
                padding: 10px 30px;
                margin: 8px;
                border: 3px solid; 
                border-radius: 12px;
            }
            QLabel {
                font-size: 80px;
                font-family: 'Distant Galaxy';
            }
            QPushButton#button1:hover{
                background-color: hsl(111, 83%, 32%);
            }
            QPushButton#button2:hover{
                background-color: red;
            }
            QPushButton#button3:hover{
                background-color: hsl(229, 69%, 24%);
            }
            QPushButton#button4:hover{
                background-color: hsl(45, 90%, 50%);
            }
        """)

        # connections
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)
        self.lap_button.clicked.connect(self.add_lap)

    def start(self):
        self.timer.start(10)

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText("00:00:00.00")
        self.lap_count = 0

        # clear laps
        while self.lap_layout.count():
            item = self.lap_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def add_lap(self):
        self.lap_count += 1
        lap_time = self.format_time(self.time)
        lap_label = QLabel(f"Lap {self.lap_count}: {lap_time}")
        lap_label.setStyleSheet("font-size: 25px; font-family: 'Consolas';")
        self.lap_layout.addWidget(lap_label)

    def format_time(self, t: QTime):
        hours = t.hour()
        minutes = t.minute()
        seconds = t.second()
        milliseconds = t.msec() // 10  # centiseconds
        return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

    def update_display(self):
        self.time = self.time.addMSecs(10)  # increment by 10 ms
        self.time_label.setText(self.format_time(self.time))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec())
