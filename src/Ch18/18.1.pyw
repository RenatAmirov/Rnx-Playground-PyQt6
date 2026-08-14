import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

class HelloWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Создаём виджеты
        label = QLabel("Привет, мир!")
        button = QPushButton("Закрыть")

        # Подключаем сигнал нажатия кнопки к закрытию окна
        button.clicked.connect(self.close)

        # Размещаем виджеты вертикально
        layout = QVBoxLayout()
        layout.addWidget(label)
        layout.addWidget(button)
        self.setLayout(layout)

        # Настраиваем окно
        self.setWindowTitle("Первая программа")
        self.resize(300, 150)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HelloWindow()
    window.show()
    sys.exit(app.exec())

    