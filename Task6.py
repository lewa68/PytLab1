import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QLabel


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.current_operation = ""
        self.first_number = 0
        self.waiting_for_second = False

    def initUI(self):
        self.setGeometry(300, 300, 300, 450)
        self.setWindowTitle("Калькулятор")

        self.example_display = QLabel("", self)
        self.example_display.setGeometry(10, 10, 280, 20)

        self.display = QLineEdit("0", self)
        self.display.setGeometry(10, 35, 280, 40)
        self.display.setReadOnly(True)

        self.buttons = []
        self.button_labels = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "C", "+"
        ]

        for i in range(len(self.button_labels)):
            btn = QPushButton(self.button_labels[i], self)
            btn.clicked.connect(self.button_click)
            self.buttons.append(btn)

        x_pos = 10
        y_pos = 90

        for i in range(len(self.buttons)):
            self.buttons[i].setGeometry(x_pos, y_pos, 60, 60)
            x_pos += 70
            if (i + 1) % 4 == 0:
                x_pos = 10
                y_pos += 70

        self.plusminus_button = QPushButton("+/-", self)
        self.plusminus_button.setGeometry(10, 380, 60, 60)
        self.plusminus_button.clicked.connect(self.toggle_sign)

        self.equals_button = QPushButton("=", self)
        self.equals_button.setGeometry(80, 380, 210, 60)
        self.equals_button.clicked.connect(self.calculate_click)

    def button_click(self):
        sender = self.sender()

        for i in range(len(self.buttons)):
            if self.buttons[i] == sender:
                self.process_button(self.button_labels[i])
                break

    def toggle_sign(self):
        current_text = self.display.text()
        if current_text != "0":
            if current_text.startswith("-"):
                self.display.setText(current_text[1:])
            else:
                self.display.setText("-" + current_text)

    def calculate_click(self):
        self.calculate()

    def process_button(self, button_text):
        if button_text.isdigit() or button_text == ".":
            self.input_number(button_text)
        elif button_text in ["+", "-", "*", "/"]:
            self.input_operation(button_text)
        elif button_text == "C":
            self.clear()

    def input_number(self, number):
        current_text = self.display.text()

        if self.waiting_for_second:
            self.display.setText(number)
            self.waiting_for_second = False
        else:
            if current_text == "0" and number != ".":
                self.display.setText(number)
            elif number == "." and "." in current_text:
                pass
            else:
                self.display.setText(current_text + number)

    def input_operation(self, operation):
        if not self.waiting_for_second:
            self.first_number = float(self.display.text())
            self.current_operation = operation
            self.waiting_for_second = True
            self.example_display.setText(f"{self.first_number} {operation}")
        else:
            self.calculate()
            self.first_number = float(self.display.text())
            self.current_operation = operation
            self.example_display.setText(f"{self.first_number} {operation}")

    def calculate(self):
        if self.current_operation and (self.waiting_for_second or self.sender() == self.equals_button):
            try:
                second_number = float(self.display.text())

                self.example_display.setText(f"{self.first_number} {self.current_operation} {second_number} =")

                if self.current_operation == "+":
                    result = self.first_number + second_number
                elif self.current_operation == "-":
                    result = self.first_number - second_number
                elif self.current_operation == "*":
                    result = self.first_number * second_number
                elif self.current_operation == "/":
                    if second_number == 0:
                        self.display.setText("Ошибка: деление на 0")
                        self.current_operation = ""
                        self.waiting_for_second = False
                        self.first_number = 0
                        return
                    else:
                        result = self.first_number / second_number

                if result.is_integer():
                    self.display.setText(str(int(result)))
                else:
                    self.display.setText(str(result))

                self.first_number = result
                self.current_operation = ""
                self.waiting_for_second = False
            except:
                self.display.setText("Ошибка")
                self.clear()

    def clear(self):
        self.display.setText("0")
        self.example_display.setText("")
        self.current_operation = ""
        self.first_number = 0
        self.waiting_for_second = False


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Calculator()
    ex.show()
    sys.exit(app.exec())