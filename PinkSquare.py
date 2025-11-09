
import sys
import os
from PyQt5 import QtGui
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from GameWidgets import *

class GameWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        if getattr(sys, 'frozen', False):
            self.application_path = os.path.dirname(sys.executable)+'/'
        elif __file__:
            self.application_path = os.path.dirname(__file__)+'/'
       
        self.ap=self.application_path
        print(self.application_path)
        self.setWindowTitle("Pyqt Unity")
        self.setFixedSize(900, 900)
        QApplication.instance().installEventFilter(self)

        self.show()
        self.scene1="""
self.game_widget=GameWidget(self)
self.game_widget.WorldwideVars["kills"]=0
self.game_widget.WorldwideVars["health"]=50


self.game_widget.scale_factor=0.3
self.setCentralWidget(self.game_widget)
self.border1=GameObject(self.game_widget,-650,-650,tags=["border"],components=[RectCollider2d(0,0,6000,200),SpriteRenderer("border",1)])
self.border1.timer.stop()

self.border2=GameObject(self.game_widget,-650,-650,tags=["border"],components=[RectCollider2d(0,0,200,6000),SpriteRenderer("border2",1)])
self.border2.timer.stop()

self.border3=GameObject(self.game_widget,-650,5350,tags=["border"],components=[RectCollider2d(0,0,6000,200),SpriteRenderer("border",1)])
self.border3.timer.stop()

self.border4=GameObject(self.game_widget,5350,-650,tags=["border"],components=[RectCollider2d(0,0,200,6000),SpriteRenderer("border2",1)])
self.border4.timer.stop()

self.player=GameObject(self.game_widget,570,570,tags=["player"],components=[SpriteRenderer(self.ap+"pink square",1,rotation=0),PlayerMovement(10),RectCollider2d(30,30,65,65),ShootAround(300),CamFollow()])


health=GameObject(self.game_widget,700,700,tags=["health"],components=[SpriteRenderer(self.ap+"healthdot",1),RectCollider2d(0,0,30,30),Health(10,'''
health=GameObject(self.gc,random.randint(-50,5200),random.randint(-50,5200),tags=["health"],components=[SpriteRenderer("healthdot",1),RectCollider2d(0,0,30,30),Health(10,self.next)])
self.gc.add_GO(health)
''')])
health=GameObject(self.game_widget,700,700,tags=["health"],components=[SpriteRenderer(self.ap+"healthdot",1),RectCollider2d(0,0,30,30),Health(10,'''
health=GameObject(self.gc,random.randint(-50,5200),random.randint(-50,5200),tags=["health"],components=[SpriteRenderer("healthdot",1),RectCollider2d(0,0,30,30),Health(10,self.next)])
self.gc.add_GO(health)
''')])
self.game_widget.add_GO(health)
self.playerface=GameObject(self.game_widget,random.randint(0,700),random.randint(0,700),components=[SpriteRenderer("eyeopen",1,rotation=0),AnimationState({"default":(100,[self.ap+"eyeopen"]),"shoot":(150,[self.ap+ "squinty"],"self.state='default'")}),FollowGameObject(30,30,self.player)],tags=["playerface"])

self.playerfg=GameObject(self.game_widget,0,0,components=[SpriteRenderer(self.ap+"fg",4,rotation=0),FollowGameObject(-4000,-4000,self.player)])
self.playerfg.z_index=200

self.game_widget.add_GO(self.playerfg) 
self.game_widget.add_GO(self.player)

self.game_widget.camera_position=QPointF(self.player.pos_x,self.player.pos_y)
self.game_widget.add_GO(self.border1)
self.game_widget.add_GO(self.border2)
self.game_widget.add_GO(self.border3)
self.game_widget.add_GO(self.border4)
self.game_widget.add_GO(self.playerface)
self.enemysp=GameObject(self.game_widget,400,400,tags=["enemysp"],components=[SpawnEnemy(100,40)])
self.game_widget.add_GO(self.enemysp)
self.enemysp2=GameObject(self.game_widget,400,400,tags=["enemysp"],components=[SpawnEnemy2(100,40)])
self.game_widget.add_GO(self.enemysp2)
self.healthnum=UI(self.game_widget,self.game_widget,99,9)
self.healthnum.up_funcs.append("self.setText(str(self.gc.WorldwideVars['health']))") 

self.killz=UI(self.game_widget,self.game_widget,199,9)
self.killz.up_funcs.append("self.setText(str(self.gc.WorldwideVars['kills']))") """

        self.start='''
self.game_widget=GameWidget(self)
self.setCentralWidget(self.game_widget)
self.playbutton=UI(self.game_widget,self.game_widget,10,10)
self.playbutton.coolio=self
self.playbutton.setText("play")
self.playbutton.onpress="""
self.coolio.execu(self.coolio.scene1)
self.parent().unpack()
"""'''
        self.lose='''
self.game_widget=GameWidget(self)
self.image=UI(self.game_widget,self.game_widget,0,0)
self.image.up_funcs.append("""
im=QPixmap("output.png")
im=im.scaled(int(im.width()/2),int(im.height()/2))
self.setPixmap(im)
""")
self.image.setFixedWidth(900)
self.image.setFixedHeight(900)
self.game_widget.add_GO(self.image)
self.setCentralWidget(self.game_widget)
self.playbutton=UI(self.game_widget,self.game_widget,10,10)
self.playbutton.coolio=self
self.playbutton.setText("play")
self.playbutton.onpress="""
self.coolio.execu(self.coolio.scene1)
self.parent().unpack()
"""'''
        self.execu(self.start)
    def execu(self,item):
        exec(item)

    def eventFilter(self, source, event):
        if event.type() == QEvent.KeyPress:
            print(event.key())
            print('KeyPress: %s [%r]' % (event.key(), source))
        return super().eventFilter(source, event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = GameWindow()
    window.show()
    sys.exit(app.exec())