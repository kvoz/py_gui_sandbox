import os
import sys
import time

os.environ["QT_API"] = "PySide6"

from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QVBoxLayout,
    QMainWindow,
    QPushButton,
    QWidget,
)
from PySide6.QtCore import QTimer

from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure

import numpy as np


def button_test(id: str):
    print(f"{id} Clicked!")


class DataSet:
    def __init__(self):
        self.n_data = 360
        self.alpha = list(
            np.linspace(
                start=0,
                stop=self.n_data * np.pi / 180,
                num=self.n_data,
                endpoint=False,
            )
        )

        self.ro = [self.cardioid_gen(x) for x in range(self.n_data)]

        self.frame = 0

    def cardioid_gen(self, step):
        alpha = [a * np.pi / 180 if a <= step else 0 for a in range(self.n_data)]
        return [2 * (1 + np.cos(a)) if a > 0 else 0 for a in alpha]

    def get_points_vec(self):
        if self.frame == 0:
            self.start_exec = time.time()

        self.frame += 1
        if self.frame >= self.n_data:
            print(f"{((time.time() - self.start_exec) * 1e3)} ms")
            self.frame = 0

        return [self.alpha, self.ro[self.frame]]


class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111, projection="polar")
        self.axes.set_theta_zero_location("N")
        self.axes.set_theta_direction(-1)
        self.axes.set_ylim([0, 5])
        super().__init__(fig)


class MainWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setMinimumSize(800, 600)

        self.canvas = MplCanvas(self, width=5, height=4, dpi=100)

        layout1 = QHBoxLayout()
        layout2 = QVBoxLayout()

        button1 = QPushButton("Button 1")
        button1.clicked.connect(lambda checked: button_test(button1.text()))

        button2 = QPushButton("Button 2")
        button2.clicked.connect(lambda checked: button_test(button2.text()))

        layout1.addWidget(button1)
        layout1.addWidget(button2)

        layout2.addLayout(layout1)
        layout2.addWidget(self.canvas)

        widget = QWidget()
        widget.setLayout(layout2)
        self.setCentralWidget(widget)

        self.ds = DataSet()

        # We need to store a reference to the plotted line
        # somewhere, so we can apply the new data to it.
        self._plot_ref = None
        self.update_plot()

        self.show()

        # Setup a timer to trigger the redraw by calling update_plot.
        self.timer = QTimer()
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()

    def update_plot(self):
        xdata, ydata = self.ds.get_points_vec()

        # Note: we no longer need to clear the axis.
        if self._plot_ref is None:
            # First time we have no plot reference, so do a normal plot.
            # .plot returns a list of line <reference>s, as we're
            # only getting one we can take the first element.
            plot_refs = self.canvas.axes.plot(xdata, ydata, "r")
            self._plot_ref = plot_refs[0]
        else:
            # We have a reference, we can use it to update the data for that line.
            self._plot_ref.set_data(xdata, ydata)

        # Trigger the canvas to update and redraw.
        self.canvas.draw()


app = QApplication(sys.argv)
w = MainWindow()
app.exec()
