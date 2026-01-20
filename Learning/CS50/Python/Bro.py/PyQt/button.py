import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton  # type: ignore
from PyQt6.QtGui import QIcon # type: ignore
from PyQt6.QtGui import QFont, QPixmap # type: ignore
from PyQt6.QtCore import Qt # type: ignore



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700 , 300, 500, 500)
        self.button = QPushButton("Click me", self)
        self.label = QLabel("Hello", self)
        self.setWindowIcon(QIcon("Bro.py\PyQt\Screenshot_1.png"))
        self.initUI()

    def initUI(self):
        self.button.setGeometry(150, 200, 200, 100)
        self.button.setStyleSheet("font-size: 30px;")
        self.button.clicked.connect(self.on_click)

    def on_click(self):
        print("Button clicked")
        self.button.setText("Clicked")
        self.button.setDisabled(True)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show() 
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
