import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel


class LatinMorseKeyboard(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 300)
        self.setWindowTitle("Морзе")

        self.display_label = QLabel("", self)
        self.display_label.setGeometry(10, 10, 380, 30)

        self.letters = []
        self.morse_codes = [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..",
            ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-",
            ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
        ]

        x_pos = 10
        y_pos = 50

        for i in range(26):
            letter = chr(65 + i)
            btn = QPushButton(letter, self)
            btn.setGeometry(x_pos, y_pos, 30, 30)
            btn.clicked.connect(self.display_morse)
            self.letters.append(btn)

            x_pos += 35
            if (i + 1) % 5 == 0:  # Переход на новую строку каждые 13 букв
                x_pos = 10
                y_pos += 35

    def display_morse(self):
        sender = self.sender()
        current_text = self.display_label.text()

        for i in range(len(self.letters)):
            if self.letters[i] == sender:
                morse_code = self.morse_codes[i]
                self.display_label.setText(current_text + " " + morse_code)
                break


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = LatinMorseKeyboard()
    ex.show()
    sys.exit(app.exec())