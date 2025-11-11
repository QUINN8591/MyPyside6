from PySide6.QtWidgets import QApplication, QWidget
import sys

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("默认大小的窗口")

#设置窗口大小，单位是像素窗口可以拖动调整大小
#window.resize(800, 300) 

#设置窗口大小，单位是像素，窗口大小固定,不能拖动调整大小
window.setFixedSize(400, 300)

width=window.width() #获取窗口宽度
height=window.height() #获取窗口高度   
print(f"窗口宽度: {width} 像素")
print(f"窗口高度: {height} 像素")



window.show()
app.exec()

