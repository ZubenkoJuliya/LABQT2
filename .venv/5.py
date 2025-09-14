import sys
import difflib
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont


class PlagiarismChecker(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('5.ui', self)

        self.setup_ui()

        self.check_button.clicked.connect(self.check_plagiarism)

    def setup_ui(self):
        self.threshold_spinbox.setDecimals(1)
        self.threshold_spinbox.setSuffix("%")

        self.similarity_progress.setMinimum(0)
        self.similarity_progress.setMaximum(100)
        self.similarity_progress.setFormat("%v%")

        font = QFont()
        font.setPointSize(10)
        self.original_text_edit.setFont(font)
        self.check_text_edit.setFont(font)

    def check_plagiarism(self):
        original_text = self.original_text_edit.toPlainText().strip()
        check_text = self.check_text_edit.toPlainText().strip()

        if not original_text or not check_text:
            self.show_result("Ошибка: оба текста должны быть заполнены!", "red")
            return

        threshold = self.threshold_spinbox.value()

        similarity = self.compare_texts(original_text, check_text)

        self.display_result(similarity, threshold)

    def compare_texts(self, text1, text2):
        lines1 = text1.split('\n')
        lines2 = text2.split('\n')

        lines1 = [line.strip() for line in lines1 if line.strip()]
        lines2 = [line.strip() for line in lines2 if line.strip()]

        if not lines1 or not lines2:
            return 0.0

        # Сравниваем построчно
        total_similarity = 0.0
        compared_pairs = 0

        for i, line1 in enumerate(lines1):
            if i < len(lines2):
                line2 = lines2[i]
                similarity = self.compare_lines(line1, line2)
                total_similarity += similarity
                compared_pairs += 1

        if compared_pairs > 0:
            return (total_similarity / compared_pairs) * 100
        else:
            return 0.0

    def compare_lines(self, line1, line2):
        if not line1 or not line2:
            return 0.0

        matcher = difflib.SequenceMatcher(None, line1.lower(), line2.lower())
        return matcher.ratio()

    def display_result(self, similarity, threshold):
        self.similarity_progress.setValue(int(similarity))

        message = f"Схожесть: {similarity:.1f}% | Порог: {threshold}%"

        if similarity >= threshold:
            color = "red"
            status = "⚠️ ВЫЯВЛЕН ПЛАГИАТ! "
            result_text = f"Высокая схожесть текстов ({similarity:.1f}%)"
        else:
            color = "green"
            status = "✅ Плагиат не обнаружен. "
            result_text = f"Низкая схожесть текстов ({similarity:.1f}%)"

        self.result_label.setText(result_text)

        self.show_status(f"{status}{message}", color)

        self.set_progressbar_color(color)

    def show_status(self, message, color):
        self.statusbar.showMessage(message)

        if color == "red":
            self.statusbar.setStyleSheet("QStatusBar { background-color: #ffcccc; color: #990000; }")
        elif color == "green":
            self.statusbar.setStyleSheet("QStatusBar { background-color: #ccffcc; color: #006600; }")
        else:
            self.statusbar.setStyleSheet("")  # Сброс стиля

    def set_progressbar_color(self, color):
        if color == "red":
            style = """
                QProgressBar {
                    border: 2px solid #990000;
                    border-radius: 5px;
                    text-align: center;
                    background-color: #ffffff;
                }
                QProgressBar::chunk {
                    background-color: #ff6666;
                }
            """
        else:
            style = """
                QProgressBar {
                    border: 2px solid #006600;
                    border-radius: 5px;
                    text-align: center;
                    background-color: #ffffff;
                }
                QProgressBar::chunk {
                    background-color: #66ff66;
                }
            """
        self.similarity_progress.setStyleSheet(style)

    def show_result(self, message, color="black"):
        self.result_label.setText(message)

        if color == "red":
            self.result_label.setStyleSheet("color: #990000; font-weight: bold;")
        elif color == "green":
            self.result_label.setStyleSheet("color: #006600; font-weight: bold;")
        else:
            self.result_label.setStyleSheet("")


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = PlagiarismChecker()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
