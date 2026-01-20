import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QRadioButton, QButtonGroup
)
from PyQt6.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("Bro.py/PyQt/Screenshot_1.png"))

        # Central widget + main layout
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout()
        central.setLayout(main_layout)

        # --- Group 1 ---
        self.button_group1 = QButtonGroup(self)
        group1_layout = QVBoxLayout()

        for text in ["Visa", "MobilePay", "Ass", "GagglePay"]:
            rb = QRadioButton(text)
            group1_layout.addWidget(rb)
            self.button_group1.addButton(rb)

        # --- Group 2 ---
        self.button_group2 = QButtonGroup(self)
        group2_layout = QVBoxLayout()

        for text in ["Backroom", "DeepWeb"]:
            rb = QRadioButton(text)
            group2_layout.addWidget(rb)
            self.button_group2.addButton(rb)

        # Add groups side by side
        main_layout.addLayout(group1_layout)
        main_layout.addLayout(group2_layout)

        # Styling
        self.setStyleSheet(
            "QRadioButton { font-size: 20px; font-family: Arial; color: green; padding: 10px; }"
        )


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
