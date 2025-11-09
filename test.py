from PyQt5 import QtGui
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
import sys


class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.mouse_pos=QPoint()
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(16)
        self.setMouseTracking(True)

    def mouseMoveEvent(self, a0) -> None:
        self.mouse_pos=a0.pos()
        return super().mouseMoveEvent(a0)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setPen(QPen(Qt.black, 2))
        painter.setBrush(QColor(255, 0, 0))

        # Convert mouse position to local coordinates
        local_pos = self.mouse_pos

        # Draw a circle at the converted mouse position
        painter.drawEllipse(local_pos.x() , local_pos.y() , 10, 10)


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 400, 300)

        widget = MyWidget()
        self.setCentralWidget(widget)


app = QApplication(sys.argv)
window = MyWindow()
window.show()
sys.exit(app.exec_())
