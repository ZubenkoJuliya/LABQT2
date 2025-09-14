import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt


class TextFlagApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('1.ui', self)

        self.btn_draw.clicked.connect(self.draw_flag)

        self.setFixedSize(self.size())

    def draw_flag(self):
        top_color = self.get_selected_color('top')
        middle_color = self.get_selected_color('middle')
        bottom_color = self.get_selected_color('bottom')

        result = f"{top_color}, {middle_color}, {bottom_color}"

        self.label_result.setText(result)

    def get_selected_color(self, stripe_type):
        if stripe_type == 'top':
            if self.radio_top_red.isChecked(): return "Красный"
            if self.radio_top_blue.isChecked(): return "Синий"
            if self.radio_top_green.isChecked(): return "Зеленый"
            if self.radio_top_yellow.isChecked(): return "Желтый"
            if self.radio_top_white.isChecked(): return "Белый"

        elif stripe_type == 'middle':
            if self.radio_middle_red.isChecked(): return "Красный"
            if self.radio_middle_blue.isChecked(): return "Синий"
            if self.radio_middle_green.isChecked(): return "Зеленый"
            if self.radio_middle_yellow.isChecked(): return "Желтый"
            if self.radio_middle_white.isChecked(): return "Белый"

        elif stripe_type == 'bottom':
            if self.radio_bottom_red.isChecked(): return "Красный"
            if self.radio_bottom_blue.isChecked(): return "Синий"
            if self.radio_bottom_green.isChecked(): return "Зеленый"
            if self.radio_bottom_yellow.isChecked(): return "Желтый"
            if self.radio_bottom_white.isChecked(): return "Белый"

        return "Неизвестный"


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = TextFlagApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
