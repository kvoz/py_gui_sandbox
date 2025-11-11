# GUI examples

Минимальные проекты с демонстрацией построения графического интерфейса пользователя. Представлены примеры с минимальной реализацией:

* `tkinter_base` - для запуска с использованием библиотеки `Tk` (отрисовка графиков через `matplotlib`),
* `qt6_base` - для запуска с использованиме библиотеки `PySide6` (отрисовка через `matplotlib`, `pyqtgraph` и `QtCharts`).

## Окружение

Для работы с примерами необходимо развернуть окружение:

```sh
conda env create -f conda.yaml
```

## PySide6

Документация: https://doc.qt.io/qtforpython-6/

Туториалы: https://www.pythonguis.com/pyside6-tutorial/

### PyQtGraph

Построено по примерам: https://www.pythonguis.com/tutorials/pyside6-plotting-pyqtgraph/

Дополнительные примеры графиков и интерактивного взаимодействия можно посмотреть через команду:

```sh
python -m pyqtgraph.examples
```

Документация: https://pyqtgraph.readthedocs.io/en/latest/index.html

### Matplotlib

Построено по примерам: https://www.pythonguis.com/tutorials/pyside6-plotting-matplotlib/
