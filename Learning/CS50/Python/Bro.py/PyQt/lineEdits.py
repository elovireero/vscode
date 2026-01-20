import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QCheckBox, QLineEdit  # type: ignore
from PyQt6.QtGui import QIcon, QFont, QPixmap # type: ignore
from PyQt6.QtCore import Qt # type: ignore
from PyQt6.QtGui import QFontDatabase




class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700 , 300, 500, 500)
        self.setWindowIcon(QIcon("Bro.py\PyQt\Screenshot_1.png"))
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        
        self.initUI()
        fonts = QFontDatabase.families()
        print(fonts)


    def initUI(self):
        self.line_edit.setGeometry(10,10,200,40)
        self.line_edit.setStyleSheet("font-size: 17px;" "font-family: 'Distant Galaxy';")
        self.line_edit.setPlaceholderText("Enter your name")

        self.button.setStyleSheet("font-size: 17px;" "font-family: 'Distant Galaxy';")
        self.button.setGeometry(210,10,100,40)
        self.button.clicked.connect(self.submit)

    def submit(self):
        print("Clicked")
        text = self.line_edit.text()
        print(f"May the force be with you {text}")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show() 
    sys.exit(app.exec())


if __name__ == "__main__":
    main()