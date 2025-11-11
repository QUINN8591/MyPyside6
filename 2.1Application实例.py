#导入qt的核心模块
from PySide6.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

#创建一个应用程序对象
app = QApplication()
#创建一个qwidget窗口
window = QWidget()
#设置窗口的标题
window.setWindowTitle("Hello, PySide6!")
#设置窗口的大小
window.resize(300, 200)

#添加一个按纽钮
button = QPushButton("Click Me", window)
button.move(100, 100)
#设置按纽字体
button.setFont(QFont("Arial", 16))
#设置按纽的颜色
button.setStyleSheet("color: red;")
#设置按纽的点击事件
button.clicked.connect(lambda: label1.setText("Hello, PySide6!"))

# 创建一个标签，并设置父窗口为window
label1 = QLabel("Hello, PySide6!", window)
label1.move(100, 80)  # 设置标签在窗口中的位置

#显示窗口
window.show()

#启动应用程序的主事件循环
app.exec()