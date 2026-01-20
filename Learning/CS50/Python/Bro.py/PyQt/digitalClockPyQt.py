import sys 
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout # pyright: ignore[reportMissingImports]
from PyQt6.QtCore import QTimer, QTime, Qt # pyright: ignore[reportMissingImports]
from PyQt6.QtGui import QIcon


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Digital Clock")    
        self.setGeometry(600, 400, 300, 100)
        self.setWindowIcon(QIcon("Bro.py\PyQt\Star_Wars_Logo.svg"))

        # Create time label
        self.time_label = QLabel("00:00:00", self)
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet("""
            font-size: 200px;
            font-family: 'Distant Galaxy';
            color: hsl(53, 80%, 54%);
        """)

        # Layout
        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        # Background
        self.setStyleSheet("background-color: black;")

        # Timer setup
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # update every 1s

        self.update_time()  # show time immediately

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss")
        self.time_label.setText(current_time)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec())
