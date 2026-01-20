import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QCheckBox  # type: ignore
from PyQt6.QtGui import QIcon, QFont, QPixmap # type: ignore
from PyQt6.QtCore import Qt # type: ignore



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700 , 300, 500, 500)
        self.setWindowIcon(QIcon("Bro.py\PyQt\Screenshot_1.png"))
        self.checkbox = QCheckBox("Do you like food?", self)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10,0,500,100)
        self.checkbox.setStyleSheet("font-size: 30px;" " font-family: Roboto;")
        self.checkbox.setChecked(False)

        self.checkbox.stateChanged.connect(self.checkbox_changed)

    def checkbox_changed(self, state):
        if state == 2:
            print("You like food")
        else:
            print("You don’t like food")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show() 
    sys.exit(app.exec())


if __name__ == "__main__":
    main()