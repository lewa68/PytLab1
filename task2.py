import sys

from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit

class result(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("вычислить")
        self.btn = QPushButton("вычислить",self)
        self.btn.resize(100, 25)
        self.btn.move(100, 100)
        self.btn.clicked.connect(self.res)
        self.LeftText = QLineEdit("",self)
        self.LeftText.resize(100,25)
        self.LeftText.move(0,100)
        self.RightText = QLineEdit("",self)
        self.RightText.resize(100,25)
        self.RightText.move(200,100)

    def res(self):
            self.text = eval(self.LeftText.text())
            self.RightText.setText(str(self.text))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = result()
    ex.show()
    sys.exit(app.exec())