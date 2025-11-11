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
)
from PySide6.QtCore import QTimer, QPointF, Qt
from PySide6.QtCharts import (
    QPolarChart,
    QValueAxis,
    QChartView,
    QScatterSeries,
)
from PySide6.QtGui import QBrush, QColor, QPen

import numpy as np


def button_test(id: str):
    print(f"{id} Clicked!")


def cardioid(phi_deg):
    return 4 * (1 + np.cos(np.deg2rad(phi_deg)))


class PolarCanvas(QChartView):
    def __init__(self):
        # Create a QPolarChart
        self.polar = QPolarChart()
        self.polar.setTitle("Polar Scatter Chart")

        # Create an angular axis (QValueAxis for angles)
        angular_axis = QValueAxis()
        angular_axis.setTickCount(9)  # 0, 45, 90, ..., 315, 360
        angular_axis.setLabelFormat("%.0f")
        angular_axis.setShadesVisible(True)
        angular_axis.setShadesBrush(QBrush(QColor(240, 240, 255)))
        self.polar.addAxis(angular_axis, QPolarChart.PolarOrientationAngular)

        # Create a radial axis (QValueAxis for distance from center)
        radial_axis = QValueAxis()
        radial_axis.setTickCount(4)
        radial_axis.setLabelFormat("%d")
        radial_axis.setRange(0, 10)  # Example range for radial values
        self.polar.addAxis(radial_axis, QPolarChart.PolarOrientationRadial)

        # Create a QScatterSeries
        self.series = QScatterSeries()
        self.series.setName("Data Points")
        self.series.setMarkerSize(3)
        self.series.setPen(QPen(QColor(Qt.darkBlue)))
        self.series.setBrush(QBrush(QColor(Qt.blue)))

        # Add null data points (angle, radius)
        self.series.append([QPointF(i, 0) for i in range(360)])
        self.polar.addSeries(self.series)

        # Attach series to axes
        self.series.attachAxis(angular_axis)
        self.series.attachAxis(radial_axis)

        # Init QChartView
        super().__init__(self.polar)

    def plot(self, xarr, yarr):
        qpointf_list = [QPointF(x, y) for x, y in zip(xarr, yarr)]
        self.series.replace(qpointf_list)


class MainWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setMinimumSize(800, 600)

        self.canvas = PolarCanvas()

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

        self.n_data = 360
        self.alpha = 0

        self.xdata = [i for i in range(self.n_data)]
        self.ydata = [0 for _ in range(self.n_data)]

        self.update_plot()
        self.show()

        # Setup a timer to trigger the redraw by calling update_plot.
        self.timer = QTimer()
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()

    def update_plot(self):
        self.ydata[self.alpha] = cardioid(self.alpha)
        self.canvas.plot(self.xdata, self.ydata)

        self.alpha += 1
        if self.alpha >= self.n_data:
            self.alpha = 0


app = QApplication(sys.argv)
w = MainWindow()
app.exec()
