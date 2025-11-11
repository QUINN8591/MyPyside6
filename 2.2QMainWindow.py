#导入QMainWindow
from PySide6.QtWidgets import QMainWindow, QApplication, QLabel, QPushButton

from PySide6.QtCore import Qt
import sys  
#创建一个应用程序对象
app = QApplication(sys.argv)
#创建一个窗口
window = QMainWindow()
#设置窗口的标题
window.setWindowTitle("这是一个QMainWindow窗口")
#设置窗口的大小
window.resize(500, 300)
#添加中央控件
label = QLabel("这是一个QMainWindow的中央控件", window)
label.setAlignment(Qt.AlignCenter)
label.setGeometry(100, 50, 300, 50)
#添加菜单栏
menu_bar = window.menuBar()
file_menu = menu_bar.addMenu("文件")
edit_menu = menu_bar.addMenu("编辑")
help_menu = menu_bar.addMenu("帮助")
#添加工具栏
tool_bar = window.addToolBar("工具栏")
#添加状态栏
status_bar = window.statusBar()
status_bar.showMessage("这是一个状态栏")
#添加按钮
button = QPushButton("按钮", window)
button.move(100, 100)
button.clicked.connect(lambda: label.setText("Hello, PySide6!"))



#显示窗口
window.show()
#运行应用程序
app.exec()
