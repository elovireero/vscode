import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout  # type: ignore
from PyQt6.QtGui import QIcon # type: ignore
from PyQt6.QtGui import QFont, QPixmap # type: ignore
from PyQt6.QtCore import Qt # type: ignore



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700 , 300, 500, 500)
        self.setWindowIcon(QIcon("Bro.py\PyQt\Screenshot_1.png"))
        self.initUI()

    def initUI(self):
        # --- Central widget + layout ---
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("#1")
        label2 = QLabel("#2")
        label3 = QLabel("#3")
        label4 = QLabel("#4")
        label5 = QLabel("#5")

        label1.setStyleSheet("background-color: red;")
        label2.setStyleSheet("background-color: blue;")
        label3.setStyleSheet("background-color: yellow;")
        label4.setStyleSheet("background-color: green;")
        label5.setStyleSheet("background-color: purple;")

        grid = QGridLayout()
        grid.addWidget(label1, 0, 0)
        grid.addWidget(label2, 0, 1)
        grid.addWidget(label3, 1, 0)
        grid.addWidget(label4, 1, 1)
        grid.addWidget(label5,1, 2)
        
        central_widget.setLayout(grid)



        # Picture--------------------------------------------------------------------------------------
        #label = QLabel(self)
        #label.setGeometry(0, 0, 250, 250)            

        #pixmap = QPixmap("Bro.py\PyQt\Screenshot_2.png")
        #label.setPixmap(pixmap)
        #label.setScaledContents(True)

        #label.setGeometry((self.width() - label.width()) //2, (self.height() - label.height()) //2, label.width(), label.height())

        # Text-----------------------------------------------------------------------------------------
        #label = QLabel("Hello", self)
        #label.setFont(QFont("Roboto", 30))
        #label.setGeometry(0, 0, 500, 100)
        #label.setStyleSheet("color: #CCDE43;" "background-color: white;" "font-weight: bold;")
        #label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

