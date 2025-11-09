import sys
from PyQt5.QtCore import Qt, QTimer, QRectF
from PyQt5.QtGui import QPainter, QColor, QBrush, QPixmap
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget
from PIL import Image
import random

class GameWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Top-Down Shooter")
        self.setFixedSize(800, 600)

        self.game_widget = GameWidget(self)
        self.setCentralWidget(self.game_widget)
    

class CircleObject:
    def __init__(self, pos_x, pos_y,components=[]):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.z_index=1
        self.srender=False
        for i in components:
            if i[0]=="collider":
                print(i[1:])
                self.colRect=(i[1:])
            if i[0]=="Sprite Renderer":
                self.srender=True
                self.image = QPixmap(i[1])
                self.image=self.image.scaled(self.image.width()*2,self.image.height()*2)
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(16)
        

    def move(self, dx, dy):
        self.pos_x += dx
        self.pos_y += dy

    def get_rect(self):
        e=self.colRect
        return QRectF(self.pos_x+e[0], self.pos_y+e[1], e[2], e[3])

    def draw(self, painter):
        if self.srender==True:
            painter.drawPixmap(self.pos_x, self.pos_y, self.image)
        pass
    def update(self):
        try:
            pass
        except:
            pass
class GameWidget(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.setFocusPolicy(Qt.StrongFocus)

        self.player = CircleObject(400, 300, components=[("collider",0,0,45,35),("Sprite Renderer","Sprite.png",2)])

        #self.player.image = self.player.image.scaled(self.player.image.width() * 2,
         #                                            self.player.image.height() * 2)
        self.direction = {}
        
        self.rects = [CircleObject(0, 0, components=[("collider",0,0,900,10),("Sprite Renderer","unnamed.jpg",2)]),
                      CircleObject(0, 60, components=[("collider",0,0,460,130)]),
                      CircleObject(0, 190, components=[("collider",0,0,260,470)])]  # Example of adding a collision rectangle

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_game)
        self.timer.start(16)  # Update the game every 16ms (approximately 60 FPS)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Draw player
        self.player.draw(painter)

        # Draw collision rectangles
        painter.setBrush(QBrush(QColor(255,0,0,100)))
        for rect in self.rects:
            rect.draw(painter)
            painter.drawRect(rect.get_rect())
        #painter.drawRect(self.player.get_rect())
        self.player.draw(painter)
    def keyPressEvent(self, event):
        step = 2

        if event.key() == Qt.Key_Left:
            self.direction[Qt.Key_Left] = [-step, 0]
        elif event.key() == Qt.Key_Right:
            self.direction[Qt.Key_Right] = [step, 0]
        elif event.key() == Qt.Key_Up:
            self.direction[Qt.Key_Up] = [0, -step]
        elif event.key() == Qt.Key_Down:
            self.direction[Qt.Key_Down] = [0, step]

    def keyReleaseEvent(self, event):
        if event.key() in self.direction:
            del self.direction[event.key()]

    def move_player(self):
        new_player_pos_x = self.player.pos_x
        new_player_pos_y = self.player.pos_y

        for dx, dy in self.direction.values():
            new_player_pos_x += dx
            new_player_pos_y += dy

        # Calculate the new position without collision
        proposed_rect = QRectF(new_player_pos_x+self.player.colRect[0], new_player_pos_y+self.player.colRect[1], self.player.colRect[2], self.player.colRect[3])

        collided = False
        for rect in self.rects:
            if proposed_rect.intersects(rect.get_rect()):
                collided = True
                break

        if not collided:
            self.player.move(new_player_pos_x - self.player.pos_x, new_player_pos_y - self.player.pos_y)




    def update_game(self):
        self.move_player()
        self.update()  # Trigger a redraw


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GameWindow()
    window.show()
    sys.exit(app.exec())
