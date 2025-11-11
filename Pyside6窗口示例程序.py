import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                                QHBoxLayout, QPushButton, QLabel, QLineEdit, 
                                QTextEdit, QMessageBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        # 设置窗口标题和大小
        self.setWindowTitle("PySide6 示例程序")
        self.setGeometry(100, 100, 600, 400)
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # 标题标签
        title_label = QLabel("欢迎使用 PySide6")
        title_label.setFont(QFont("Arial", 20, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # 输入区域
        input_layout = QHBoxLayout()
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("请输入你的名字...")
        input_layout.addWidget(QLabel("姓名:"))
        input_layout.addWidget(self.name_input)
        main_layout.addLayout(input_layout)
        
        # 文本显示区域
        self.text_display = QTextEdit()
        self.text_display.setReadOnly(True)
        self.text_display.setPlaceholderText("输出信息将显示在这里...")
        main_layout.addWidget(self.text_display)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        # 问候按钮
        greet_btn = QPushButton("问候")
        greet_btn.clicked.connect(self.greet_user)
        button_layout.addWidget(greet_btn)
        
        # 清空按钮
        clear_btn = QPushButton("清空")
        clear_btn.clicked.connect(self.clear_text)
        button_layout.addWidget(clear_btn)
        
        # 关于按钮
        about_btn = QPushButton("关于")
        about_btn.clicked.connect(self.show_about)
        button_layout.addWidget(about_btn)
        
        main_layout.addLayout(button_layout)
        
        # 计数器
        self.click_count = 0
        self.counter_label = QLabel(f"点击次数: {self.click_count}")
        self.counter_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.counter_label)
    
    def greet_user(self):
        """问候用户"""
        name = self.name_input.text().strip()
        if name:
            greeting = f"你好, {name}! 很高兴见到你! 😊\n"
            self.text_display.append(greeting)
            self.click_count += 1
            self.counter_label.setText(f"点击次数: {self.click_count}")
        else:
            QMessageBox.warning(self, "警告", "请先输入你的名字!")
    
    def clear_text(self):
        """清空文本"""
        self.text_display.clear()
        self.name_input.clear()
        self.click_count = 0
        self.counter_label.setText(f"点击次数: {self.click_count}")
    
    def show_about(self):
        """显示关于对话框"""
        QMessageBox.information(
            self,
            "关于",
            "PySide6 示例程序\n\n"
            "这是一个简单的 PySide6 窗口示例。\n"
            "演示了基本的 GUI 组件和事件处理。\n\n"
            "版本: 1.0"
        )


def main():
    # 创建应用程序
    app = QApplication(sys.argv)
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec())


if __name__ == "__main__":
    main()