import os
import sys

os.environ["QT_API"] = "PySide6"

from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QVBoxLayout,
    QMainWindow,
    QPushButton,
    QWidget,
    QGraphicsEllipseItem,
)
from PySide6.QtCore import QTimer
from PySide6.QtGui import QColor

import pyqtgraph as pg

import numpy as np


def button_test(id: str):
    print(f"{id} Clicked!")


class PyQtGraphCanvas(pg.PlotWidget):
    def __init__(self):
        super().__init__()

        self.setBackground("w")
        self.setAspectLocked(True)

        # Add polar grid lines
        for r in range(1, 6, 1):
            circle = QGraphicsEllipseItem(-r, -r, r * 2, r * 2)
            circle.setPen(pg.mkPen(0.2))
            circle_lbl = pg.TargetItem(
                pos=(0, r),
                size=1,
                labelOpts={
                    "color": (0, 0, 0),
                },
                label=f"{r:.0f}",
                movable=False,
            )
            self.addItem(circle)
            self.addItem(circle_lbl)

        for a in range(0, 360, 45):
            line = pg.InfiniteLine(
                movable=False,
                angle=90 - a,
                pen=pg.mkPen(QColor(0, 0, 0)),
                labelOpts={
                    "position": 0.95,
                    "color": (0, 0, 0),
                    "movable": False,
                },
                label=f"{a:.0f}",
            )
            self.addItem(line)


class MainWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setMinimumSize(800, 600)

        self.canvas = PyQtGraphCanvas()

        layout1 = QHBoxLayout()
        layout2 = QVBoxLayout()

        button1 = QPushButton("Button 1")
        button1.clicked.connect(lambda: button_test(button1.text()))

        button2 = QPushButton("Button 2")
        button2.clicked.connect(lambda: button_test(button2.text()))

        layout1.addWidget(button1)
        layout1.addWidget(button2)

        layout2.addLayout(layout1)
        layout2.addWidget(self.canvas)

        widget = QWidget()
        widget.setLayout(layout2)
        self.setCentralWidget(widget)

        n_data = 360
        self.alpha = list(
            np.linspace(
                start=0,
                stop=n_data * 2 * np.pi / 360,
                num=n_data,
                endpoint=False,
            )
        )

        self.xdata = [0 for _ in range(n_data)]
        self.ydata = [0 for _ in range(n_data)]

        # We need to store a reference to the plotted line
        # somewhere, so we can apply the new data to it.
        self._plot_ref = None
        self.pen = pg.mkPen(color=(255, 0, 0), width=2)
        self.update_plot()

        self.show()

        # Setup a timer to trigger the redraw by calling update_plot.
        self.timer = QTimer()
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()

    def update_plot(self):
        # Drop off the first y element, append a new one.
        # Rotated axis for north orientation of polar plot
        self.ydata = self.ydata[1:] + [
            2 * (1 + np.cos(self.alpha[1])) * np.cos(self.alpha[1])
        ]
        self.xdata = self.xdata[1:] + [
            2 * (1 + np.cos(self.alpha[1])) * np.sin(self.alpha[1])
        ]

        # Update angle val
        self.alpha = self.alpha[1:] + [self.alpha[0]]

        # Note: we no longer need to clear the axis.
        if self._plot_ref is None:
            # First time we have no plot reference, so do a normal plot.
            # .plot returns a list of line <reference>s, as we're
            # only getting one we can take the first element.
            self._plot_ref = self.canvas.plot(self.xdata, self.ydata, pen=self.pen)
        else:
            # We have a reference, we can use it to update the data for that line.
            self._plot_ref.setData(self.xdata, self.ydata)


app = QApplication(sys.argv)
w = MainWindow()
app.exec()
