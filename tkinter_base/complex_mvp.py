import tkinter as tk
from tkinter import ttk

import matplotlib
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

import numpy as np

matplotlib.use("TkAgg")


def button_test(id: str):
    print(f"{id} Clicked!")


class MplCanvas(FigureCanvasTkAgg):
    def __init__(self, parent, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111, projection="polar")
        self.axes.set_theta_zero_location("N")
        self.axes.set_theta_direction(-1)
        super().__init__(fig, master=parent)


class Window(tk.Tk):
    def __init__(self, app_name, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.app_name = app_name
        self.title(app_name)
        self.minsize(800, 600)
        self.protocol("WM_DELETE_WINDOW", self._quit)

        self.layout1 = ttk.Frame(self)
        self.layout2 = ttk.Frame(self)

        self.canvas = MplCanvas(self.layout2, width=5, height=4, dpi=100)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # Button widgets
        self.btn_1 = tk.Button(
            self.layout1, text="Button 1", command=lambda: button_test(id=1)
        )
        self.btn_2 = tk.Button(
            self.layout1, text="Button 2", command=lambda: button_test(id=2)
        )

        # Placing button widgets
        self.btn_1.pack(side="left", fill="x", expand=True)
        self.btn_2.pack(side="left", fill="x", expand=True)

        self.layout1.pack(fill="x", expand=False)
        self.layout2.pack(fill="both", expand=True)

        n_data = 360
        self.xdata = list(
            np.linspace(
                start=0,
                stop=n_data * 2 * np.pi / 360,
                num=n_data,
                endpoint=False,
            )
        )
        self.ydata = [0 for _ in range(n_data)]

        # We need to store a reference to the plotted line
        # somewhere, so we can apply the new data to it.
        self._plot_ref = None
        self.update_plot()

        # Start internal timer
        self.after(100, self.update_plot)

    def update_plot(self):
        # Drop off the first y element, append a new one.
        self.ydata = self.ydata[1:] + [2 * (1 + np.cos(self.xdata[1]))]

        # Update angle val
        self.xdata = self.xdata[1:] + [self.xdata[0]]

        # Note: we no longer need to clear the axis.
        if self._plot_ref is None:
            # First time we have no plot reference, so do a normal plot.
            # .plot returns a list of line <reference>s, as we're
            # only getting one we can take the first element.
            plot_refs = self.canvas.axes.plot(self.xdata, self.ydata, "r")
            self._plot_ref = plot_refs[0]
        else:
            # We have a reference, we can use it to update the data for that line.
            self._plot_ref.set_data(self.xdata, self.ydata)

        # Trigger the canvas to update and redraw.
        self.canvas.draw()

        # Reschedule function itself
        self.after(100, self.update_plot)

    def _quit(self):
        # Kill app
        self.quit()
        self.destroy()


if __name__ == "__main__":
    win = Window(app_name="Dynamic plot")
    win.mainloop()
