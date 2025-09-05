import sys
import random
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QSpinBox, QCheckBox, QPlainTextEdit


class Rest(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 350)
        self.setWindowTitle("Заказ")

        self.checkboxes = []
        self.spinboxes = []
        self.prices = []
        self.names = ["Борщ", "Пельмени", "Оливье"]

        for i in range(len(self.names)):
            price = random.randint(100, 3000)
            self.prices.append(price)

            cb = QCheckBox(f"{self.names[i]} {self.prices[i]}р", self)
            cb.move(10, 10 + i * 30)
            cb.stateChanged.connect(self.order)
            self.checkboxes.append(cb)

            sb = QSpinBox(self)
            sb.move(150, 10 + i * 30)
            sb.setRange(1, 10)
            sb.setValue(1)
            sb.setEnabled(False)
            sb.valueChanged.connect(self.spinbox)
            self.spinboxes.append(sb)

        self.cheque = QPlainTextEdit(self)
        self.cheque.setGeometry(10, 120, 300, 150)
        self.cheque.setReadOnly(True)

        self.clear_btn = QPushButton("Очистить заказ", self)
        self.clear_btn.move(10, 280)
        self.clear_btn.clicked.connect(self.clear_order)

        self.order()

    def order(self):

        for i in range(len(self.checkboxes)):
            if not self.checkboxes[i].isChecked():
                self.spinboxes[i].setValue(1)
            self.spinboxes[i].setEnabled(self.checkboxes[i].isChecked())

        text = ""
        summa = 0

        for i in range(len(self.checkboxes)):
            if self.checkboxes[i].isChecked():
                kol = self.spinboxes[i].value()
                cena = self.prices[i] * kol
                text += f"{self.names[i]} {kol} шт = {cena}р\n"
                summa += cena

        if summa > 0:
            text += f"Всего: {summa}р"
        else:
            text = "Выберите блюда"

        self.cheque.setPlainText(text)

    def spinbox(self):
        sender = self.sender()

        for i in range(len(self.spinboxes)):
            if self.spinboxes[i] == sender:
                pass

        self.order()

    def clear_order(self):

        for i in range(len(self.checkboxes)):
            self.checkboxes[i].setChecked(False)
            self.spinboxes[i].setValue(1)

        self.order()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Rest()
    ex.show()
    sys.exit(app.exec())