import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import QDateTime


class SimpleDiaryApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('2.ui', self)

        self.add_button.clicked.connect(self.add_event_simple)
        self.delete_button.clicked.connect(self.delete_event_simple)

        now = QDateTime.currentDateTime()
        self.calendar.setSelectedDate(now.date())
        self.time_edit.setTime(now.time())

    def add_event_simple(self):
        name = self.event_name_input.text().strip()
        if not name:
            QtWidgets.QMessageBox.warning(self, "Ошибка", "Введите название!")
            return

        date = self.calendar.selectedDate().toString("dd.MM.yyyy")
        time = self.time_edit.time().toString("HH:mm")

        event_text = f"{date} {time} - {name}"
        self.events_list.addItem(event_text)

        # Сортируем простым способом
        items = []
        for i in range(self.events_list.count()):
            items.append(self.events_list.item(i).text())

        items.sort()

        self.events_list.clear()
        for item_text in items:
            self.events_list.addItem(item_text)

        self.event_name_input.clear()
        print(f"Добавлено: {event_text}")

    def delete_event_simple(self):
        row = self.events_list.currentRow()
        if row >= 0:
            self.events_list.takeItem(row)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = SimpleDiaryApp()
    window.show()
    sys.exit(app.exec())
