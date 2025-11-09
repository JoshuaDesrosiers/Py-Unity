
import sys
from PyQt5 import QtGui
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from GameWidgets import *

class GameWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pyqt Unity")
        self.setFixedSize(900, 900)
        self.show()
        self.game_widget=GameWidget(self)
        self.game_widget.scale_factor=3

        self.game_widget.camera_position=QPointF(-1000,-1000)
        self.setCentralWidget(self.game_widget)
        self.inventoryslots=3
        self.inventory=[]
        for i in range(self.inventoryslots):
            self.inventory.append(UI(self.game_widget,self.game_widget,20+i*37,370,image=QPixmap("Ui/Ui").scaled(52,52)))
        
        self.player=GameObject(self.game_widget,0,0,components=[PlayerMovement1(1),
                                                                SpriteRenderer("Playerr",1,rotation=0),
                                                                RectCollider2d(11,20,9,5),
                                                                AnimationState({'up':(140,['Playerr/5','Playerr/6','Playerr/7','Playerr/8','Playerr/9']),
                                                                                'default':(200,['Playerr/0']),
                                                                                'down':(140,['Playerr/0','Playerr/1','Playerr/2','Playerr/3','Playerr/4']),
                                                                                'right':(150,['Playerr/11','Playerr/14']),
                                                                                'left':(150,['Playerr/13','Playerr/12'])})])
        
        


        
        self.player.z_index=2

        RuleSet = {
    "ffffffff":"null.png",
    "ffff????":"null.png",
    "ttttf??f":"forwardslash",
    "tttt?ff?":"backslash",
    "ttttf???":"brc",
    "tttt???f":"tlc",
    "tttt?f??":"trc",
    "tttt??f?":"blc",
    "tttt????":"center",
    "fttt????":"topbar",
    "tftt????":"bottombar",
    "ttft????":"leftbar",
    "tttf????":"rightbar",
    "?t?t????":"tl",
    "t??t????":"bl",
    "t?t?????":"br",
    "?tt?????":"tr"


}

        diag=['','','','','','']
        array=[[0,0,1,1,1,1,0,0],
               [0,1,1,1,1,1,0,0],
               [0,1,1,1,1,1,0,0],
               [0,1,1,1,1,1,0,0],
               [0,1,1,1,1,1,0,0],]
        cool=autotile(array)
        arrayColliders=[]
        oh=0
        for i in cool:
            oh=oh+1
            count=0
            for x in i:
                count=count+1
                if x[8]==True:
                    name=''
                    for loke in RuleSet:
                        name=''
                        for p in x[0:8]:
                            if p:
                                name=name+'t'
                            else:
                                name=name+'f'
                        
                        if RuleMatch(loke,name):
                            name=RuleSet[loke]
                            e=QPixmap('Tiles/'+name)
                            arrayColliders.append(GameObject(self.game_widget,(32*(count)+3),(32*(oh)+3),components=[SpriteRenderer(e,1)]))
                            
                            if name=='center':
                                arrayColliders[-1].z_index=0
                            break
                

        for i in arrayColliders:
            self.game_widget.add_GO(i)

        self.game_widget.add_GO(self.player)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GameWindow()
    window.show()
    sys.exit(app.exec())