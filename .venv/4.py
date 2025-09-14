import sys
import random
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt


class StonesGame(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('4.ui', self)

        self.total_stones = 0
        self.current_stones = 0
        self.game_active = False
        self.player_turn = True

        self.new_game_button.clicked.connect(self.start_new_game)
        self.take1_button.clicked.connect(lambda: self.player_take(1))
        self.take2_button.clicked.connect(lambda: self.player_take(2))
        self.take3_button.clicked.connect(lambda: self.player_take(3))
        self.custom_take_button.clicked.connect(self.player_custom_take)

        self.setup_ui()

    def setup_ui(self):

        self.log_textedit.setReadOnly(True)

        self.stones_spinbox.setMinimum(4)
        self.custom_take_spinbox.setMinimum(1)
        self.custom_take_spinbox.setMaximum(3)

        self.update_status("Готов к игре. Нажмите 'Новая игра' чтобы начать.")

    def start_new_game(self):
        """Начало новой игры"""
        self.total_stones = self.stones_spinbox.value()
        self.current_stones = self.total_stones
        self.game_active = True
        self.player_turn = True

        self.update_stones_display()
        self.update_turn_label()
        self.log_textedit.clear()
        self.add_to_log(f"Начало новой игры! В куче {self.total_stones} камней.")
        self.add_to_log("Игрок ходит первым.")
        self.update_status("Ваш ход! Выберите сколько камней взять.")

        self.set_buttons_enabled(True)

    def player_take(self, amount):
        if not self.game_active or not self.player_turn:
            return

        if amount < 1 or amount > 3:
            self.update_status("Ошибка: можно взять только 1-3 камня!")
            return

        if amount > self.current_stones:
            self.update_status("Ошибка: нельзя взять больше камней чем есть в куче!")
            return

        self.make_move(amount, "Игрок")

    def player_custom_take(self):
        if not self.game_active or not self.player_turn:
            return

        amount = self.custom_take_spinbox.value()
        self.player_take(amount)

    def make_move(self, amount, player):
        self.current_stones -= amount
        self.add_to_log(f"{player} берёт {amount} камней. Осталось: {self.current_stones}")

        if self.current_stones == 0:
            self.end_game(player)
            return

        self.player_turn = not self.player_turn
        self.update_stones_display()
        self.update_turn_label()

        # Ход компьютера
        if not self.player_turn and self.game_active:
            self.computer_move()

    def computer_move(self):
        self.update_status("Ход компьютера...")

        QtWidgets.QApplication.processEvents()
        QtWidgets.QApplication.processEvents()

        optimal_move = self.calculate_optimal_move()

        self.make_move(optimal_move, "Компьютер")

    def calculate_optimal_move(self):
        """Расчет оптимального хода для компьютера"""
        # Выигрышная стратегия: оставлять противнику количество камней, кратное 4
        remainder = self.current_stones % 4

        if remainder == 0:
            # Если уже кратное 4, берем случайное количество (1-3)
            return random.randint(1, min(3, self.current_stones))
        else:
            # Берем столько, чтобы оставить кратное 4
            return remainder

    def end_game(self, winner):
        self.game_active = False
        self.set_buttons_enabled(False)

        if winner == "Игрок":
            message = "Поздравляем! Вы выиграли!"
            self.add_to_log("🎉 Игрок выиграл!")
        else:
            message = "Компьютер выиграл. Попробуйте ещё раз!"
            self.add_to_log("💻 Компьютер выиграл.")

        self.update_status(message)
        self.add_to_log("Игра окончена. Нажмите 'Новая игра' чтобы сыграть снова.")

    def update_stones_display(self):
        self.current_stones_label.setText(f"Текущее количество: {self.current_stones}")

    def update_turn_label(self):
        if self.player_turn:
            self.turn_label.setText("Ваш ход! Возьмите 1-3 камня")
        else:
            self.turn_label.setText("Ход компьютера...")

    def update_status(self, message):
        self.status_label.setText(message)

    def add_to_log(self, message):
        self.log_textedit.append(message)
        self.log_textedit.verticalScrollBar().setValue(
            self.log_textedit.verticalScrollBar().maximum()
        )

    def set_buttons_enabled(self, enabled):
        self.take1_button.setEnabled(enabled)
        self.take2_button.setEnabled(enabled)
        self.take3_button.setEnabled(enabled)
        self.custom_take_button.setEnabled(enabled)
        self.custom_take_spinbox.setEnabled(enabled)


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = StonesGame()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
