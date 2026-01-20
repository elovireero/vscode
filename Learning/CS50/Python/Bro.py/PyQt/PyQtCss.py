import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QCheckBox  # type: ignore
from PyQt6.QtGui import QIcon, QFont, QPixmap # type: ignore
from PyQt6.QtCore import Qt # type: ignore



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setWindowIcon(QIcon("Bro.py\PyQt\Screenshot_1.png"))
        
        self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")

        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)

        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet("""
            QPushButton {
                font-size: 40px;
                font-family: 'Distant Galaxy';
                padding: 15px 75px;
                margin: 15px;
                border : 4px solid; 
                border-radius: 15px;
            }
            QPushButton#button1{
                background-color: hsl(111, 83%, 52%);
                           }
            QPushButton#button2{
                background-color: hsl(229, 69%, 44%);
                           }
            QPushButton#button3{
                background-color: hsl(30, 100%, 50%);
                           }


            QPushButton#button1:hover{
                background-color: hsl(111, 83%, 32%);
                           }
            QPushButton#button2:hover{
                background-color: hsl(229, 69%, 24%);
                           }
            QPushButton#button3:hover{
                background-color: hsl(30, 100%, 30%);
                           }
        """)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show() 
    sys.exit(app.exec())


if __name__ == "__main__":
    main()