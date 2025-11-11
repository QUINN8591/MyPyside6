from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout
import sys


#创建一个应用程序对象
app = QApplication(sys.argv)

#创建一个qwidget窗口
window = QWidget()

window.setWindowTitle("窗口的显示和隐藏示例")
window.resize(400, 300) 


window.show()  # 显示窗口，默认是隐藏的

#创建窗口2
window2 = QWidget()
window2.setWindowTitle("窗口2")
window2.resize(200, 100)
window2.move(500, 200)
window2.show()

#在窗口1上创建2个按钮，一个用于隐藏窗口2，一个用于显示窗口2
hide_btn = QPushButton("隐藏窗口1", window)
hide_btn.clicked.connect(lambda: window2.hide()) #点击按钮隐藏窗口1
hide_btn.move(0, 0)
hide_btn.show()
show_btn = QPushButton("显示窗口1", window)
show_btn.move(0, 50)
show_btn.show()
show_btn.clicked.connect(lambda: window2.show()) #点击按钮显示窗口1      



#window.close()  # 关闭窗口，退出应用程序
print("--------------11-------------")
app.exec()  # 启动应用程序的主事件循环
print("--------------22-------------")
