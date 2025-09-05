import sys

from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit

class thrower(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.count=0

    def initUI(self):
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("перекидыватель")
        self.btn = QPushButton("-->",self)
        self.btn.resize(25, 25)
        self.btn.move(100, 100)
        self.btn.clicked.connect(self.throw)
        self.LeftText = QLineEdit("",self)
        self.LeftText.resize(100,25)
        self.LeftText.move(0,100)
        self.RightText = QLineEdit("",self)
        self.RightText.resize(100,25)
        self.RightText.move(125,100)

    def throw(self):
        if (self.count % 2 == 0):
            text = self.LeftText.text()
            self.RightText.setText(text)
            self.LeftText.setText("")
            self.btn.setText("<--")
            self.count += 1
        else:
            text = self.RightText.text()
            self.LeftText.setText(text)
            self.RightText.setText("")
            self.btn.setText("-->")
            self.count+=1
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = thrower()
    ex.show()
    sys.exit(app.exec())

