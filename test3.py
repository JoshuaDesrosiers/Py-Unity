from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import QApplication, QWidget
import sys


class GameWidget(QWidget):
    def __init__(self, parent, backgroundColor=Qt.white, colIm=None, awake="", upFunc=""):
        super().__init__(parent)
        # -- Let's set focus to the scene alone --
        self.setFocusPolicy(Qt.StrongFocus)

        # Camera properties
        self.camera_position = QPointF(0, 0)
        self.camera_width = 400
        self.camera_height = 300

        # -- Let's initiate our awake functions --
        exec(awake)

        # -- Let's make our scene update --
        self.updateFuncs = upFunc
        self.uc_scripts = []
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_game)
        self.timer.start(16)
        self.mylist = []
        self.kpe = []
        self.kre = []

        # Mouse interaction
        self.setMouseTracking(True)
        self.mouse_pos = QPointF(0, 0)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QBrush(QColor(255, 0, 0, 50)))

        # Set the painter's translation based on the camera position
        painter.translate(-self.camera_position)

        # Draw objects within the camera view
        for obj in self.mylist:
            if obj.srender:
                obj.draw(obj, painter)

        # Draw the camera view
        painter.setBrush(QBrush(Qt.NoBrush))
        painter.setPen(Qt.red)
        painter.drawRect(0, 0, self.camera_width, self.camera_height)

    def update_game(self):
        # -- Let's trigger our Update functions --
        exec(self.updateFuncs)

        # -- Let's actually update the scene --
        self.update()

    def add_GO(self, obj):
        self.mylist.append(obj)
        self.mylist = sorted(self.mylist, key=lambda x: x.z_index)

    def LoadScriptsFromDir(self):
        pass

    def LoadScriptsManually(self):
        pass

    def keyPressEvent(self, event):
        key = event.key()
        for listener in self.kpe:
            if listener.KeyCode == key:
                Owner = listener.Owner
                exec(listener.todo)

    def keyReleaseEvent(self, event):
        key = event.key()
        for listener in self.kre:
            if listener.Owner.direction.get(key):
                Owner = listener.Owner
                exec(listener.todo)

    def mouseMoveEvent(self, event):
        self.mouse_pos = event.pos()
        self.update_camera()

    def update_camera(self):
        # Update the camera position based on the mouse position
        mouse_x = self.mouse_pos.x()
        mouse_y = self.mouse_pos.y()

        if mouse_x < self.camera_width / 2:
            self.camera_position.setX(0)
        elif mouse_x > self.width() - self.camera_width / 2:
            self.camera_position.setX(self.width() - self.camera_width)
        else:
            self.camera_position.setX(mouse_x - self.camera_width / 2)

        if mouse_y < self.camera_height / 2:
            self.camera_position.setY(0)
        elif mouse_y > self.height() - self.camera_height / 2:
            self.camera_position.setY(self.height() - self.camera_height)
        else:
            self.camera_position.setY(mouse_y - self.camera_height / 2)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    widget = GameWidget(None)
    widget.setGeometry(100, 100, 800, 600)
    widget.show()

    sys.exit(app.exec_())
