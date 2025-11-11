import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCharts import QPolarChart, QValueAxis, QScatterSeries
from PySide6.QtGui import QColor, QBrush, QPen
from PySide6.QtCore import Qt, QPointF

import numpy as np


def cardioid(phi_deg):
    return QPointF(phi_deg, 2 * (1 + np.cos(np.deg2rad(phi_deg))))


class PolarChartExample(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 QPolarChart Example")
        self.setGeometry(100, 100, 800, 600)

        # Create a QPolarChart
        chart = QPolarChart()
        chart.setTitle("Polar Scatter Chart")

        # Create an angular axis (QValueAxis for angles)
        angular_axis = QValueAxis()
        angular_axis.setTickCount(9)  # 0, 45, 90, ..., 315, 360
        angular_axis.setLabelFormat("%.0f°")
        angular_axis.setShadesVisible(True)
        angular_axis.setShadesBrush(QBrush(QColor(240, 240, 255)))
        chart.addAxis(angular_axis, QPolarChart.PolarOrientationAngular)

        # Create a radial axis (QValueAxis for distance from center)
        radial_axis = QValueAxis()
        radial_axis.setTickCount(5)
        radial_axis.setLabelFormat("%d")
        radial_axis.setRange(0, 10)  # Example range for radial values
        chart.addAxis(radial_axis, QPolarChart.PolarOrientationRadial)

        # Create a QScatterSeries
        series = QScatterSeries()
        series.setName("Data Points")
        series.setMarkerSize(10)
        series.setPen(QPen(QColor(Qt.darkBlue)))
        series.setBrush(QBrush(QColor(Qt.blue)))

        # Add data points (angle, radius)
        for i in range(0, 360, 1):
            series.append(cardioid(i))

        chart.addSeries(series)

        # Attach series to axes
        series.attachAxis(angular_axis)
        series.attachAxis(radial_axis)

        # Create a QChartView to display the chart
        from PySide6.QtCharts import QChartView

        chart_view = QChartView(chart)
        # chart_view.setRenderHint(QPainter.Antialiasing)  # type: ignore

        self.setCentralWidget(chart_view)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PolarChartExample()
    window.show()
    sys.exit(app.exec())
