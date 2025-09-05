import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QCheckBox


class WidgetManager(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 200)
        self.setWindowTitle("Управление виджетами")

        self.widgets = []
        self.checkboxes = []

        label = QLabel("Текст", self)
        label.move(200, 10)
        self.widgets.append(label)

        label_checkbox = QCheckBox("Показать Label", self)
        label_checkbox.move(10, 10)
        label_checkbox.setChecked(True)
        label_checkbox.stateChanged.connect(self.toggle_widget)
        self.checkboxes.append(label_checkbox)

        button = QPushButton("Кнопка", self)
        button.move(200, 40)
        button.resize(80, 25)
        self.widgets.append(button)

        button_checkbox = QCheckBox("Показать Button", self)
        button_checkbox.move(10, 40)
        button_checkbox.setChecked(True)
        button_checkbox.stateChanged.connect(self.toggle_widget)
        self.checkboxes.append(button_checkbox)

        lineedit = QLineEdit("Текст", self)
        lineedit.move(200, 70)
        lineedit.resize(100, 25)
        self.widgets.append(lineedit)

        lineedit_checkbox = QCheckBox("Показать LineEdit", self)
        lineedit_checkbox.move(10, 70)
        lineedit_checkbox.setChecked(True)
        lineedit_checkbox.stateChanged.connect(self.toggle_widget)
        self.checkboxes.append(lineedit_checkbox)

    def toggle_widget(self, state):
        sender = self.sender()
        for i in range(len(self.checkboxes)):
            if self.checkboxes[i] == sender:
                if state == 2:
                    self.widgets[i].show()
                else:
                    self.widgets[i].hide()
                break


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = WidgetManager()
    ex.show()
    sys.exit(app.exec())