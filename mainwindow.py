from PyQt6.QtWidgets import QApplication, QMainWindow, QListWidgetItem, QInputDialog
from PyQt6.uic import loadUi
from PyQt6 import QtCore, QtGui
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("mainwindow.ui", self)

        self.data = {}  # date: [(text, checked)]

        self.calendarWidget.selectionChanged.connect(self.updateTaskList)
        self.pushButton.clicked.connect(self.saveTasks)         # Зберегти зміни
        self.pushButton_2.clicked.connect(self.addNewTask)      # Нове завдання
        self.pushButton_3.clicked.connect(self.deleteLastTask)  # Видалити останнє

        self.update_calendar_marks()
        self.updateTaskList()

    def getDate(self):
        d = self.calendarWidget.selectedDate()
        return f"{d.year()}-{d.month()}-{d.day()}"

    def updateTaskList(self):
        self.tasklistWidget.clear()
        date = self.getDate()

        tasks = self.data.get(date, [])
        for text, checked in tasks:
            item = QListWidgetItem(text)
            item.setFlags(
                item.flags()
                | QtCore.Qt.ItemFlag.ItemIsUserCheckable
            )
            item.setCheckState(
                QtCore.Qt.CheckState.Checked if checked else QtCore.Qt.CheckState.Unchecked
            )
            self.tasklistWidget.addItem(item)

    # ------------------- Додаємо новий таск через діалог 
    def addNewTask(self):
        text, ok = QInputDialog.getText(self, "Нове завдання", "Введіть текст завдання:")
        if not ok or not text.strip():
            return  # користувач скасував або ввів пустий текст

        date = self.getDate()
        if date not in self.data:
            self.data[date] = []

        self.data[date].append((text.strip(), False))
        self.updateTaskList()
        self.update_calendar_marks()

    # ------------------- Видалити останнє 
    def deleteLastTask(self):
        date = self.getDate()
        if date in self.data and self.data[date]:
            self.data[date].pop()

        self.updateTaskList()
        self.update_calendar_marks()

    # ------------------- Зберегти стан чекбоксів 
    def saveTasks(self):
        date = self.getDate()
        tasks = []
        for i in range(self.tasklistWidget.count()):
            item = self.tasklistWidget.item(i)
            tasks.append((
                item.text(),
                item.checkState() == QtCore.Qt.CheckState.Checked
            ))
        self.data[date] = tasks
        self.update_calendar_marks()

    # ------------------- Підсвічування дат 
    def update_calendar_marks(self):
        cal = self.calendarWidget
        fmt_clear = QtGui.QTextCharFormat()

        # очистити всі дати
        for d in list(self.data.keys()):
            y, m, dd = map(int, d.split("-"))
            cal.setDateTextFormat(QtCore.QDate(y, m, dd), fmt_clear)

        # формат підсвічування
        fmt = QtGui.QTextCharFormat()
        fmt.setBackground(QtGui.QColor(180, 210, 255))

        # підсвічуємо тільки ті дати, де є задачі
        for d, tasks in self.data.items():
            if not tasks:
                continue  # порожні списки не підсвічуємо, бо був такий баг
            y, m, dd = map(int, d.split("-"))
            cal.setDateTextFormat(QtCore.QDate(y, m, dd), fmt)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

