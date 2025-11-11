import sys

from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QWidget,
)


def button_test(id: str):
    print(f"{id} Clicked!")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        layout1 = QHBoxLayout()

        button1 = QPushButton("Button 1")
        button1.clicked.connect(lambda checked: button_test(button1.text()))

        button2 = QPushButton("Button 2")
        button2.clicked.connect(lambda checked: button_test(button2.text()))

        layout1.addWidget(button1)
        layout1.addWidget(button2)

        widget = QWidget()
        widget.setLayout(layout1)
        self.setCentralWidget(widget)


app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My App")

        # Set the central widget of the Window.
        self.setCentralWidget(button)
