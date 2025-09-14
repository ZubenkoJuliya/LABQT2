import sys
from PyQt6 import QtWidgets, uic


class SimpleAddressBook(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('3.ui', self)

        self.add_button.clicked.connect(self.add_contact)
        self.delete_button.clicked.connect(self.delete_contact)
        self.clear_button.clicked.connect(self.clear_contacts)

    def add_contact(self):
        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()

        if name and phone:
            contact_text = f"{name}: {phone}"
            self.contacts_list.addItem(contact_text)
            self.name_input.clear()
            self.phone_input.clear()
        else:
            QtWidgets.QMessageBox.warning(self, "Ошибка", "Заполните оба поля!")

    def delete_contact(self):
        row = self.contacts_list.currentRow()
        if row >= 0:
            self.contacts_list.takeItem(row)

    def clear_contacts(self):
        self.contacts_list.clear()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = SimpleAddressBook()
    window.show()
    sys.exit(app.exec())
