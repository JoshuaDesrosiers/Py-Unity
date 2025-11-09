import sys
from PyQt5 import QtGui
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import pyautogui
import random
import math

def convert_coordinate_to_rotated_plane(x, y, object_x, object_y, rotation_angle):
    # Translate the coordinate system to the object's position
    translated_x = x - object_x
    translated_y = y - object_y

    # Reverse rotate the coordinate by the negative of the rotation angle
    radian_angle = math.radians(-rotation_angle)
    rotated_x = translated_x * math.cos(radian_angle) - translated_y * math.sin(radian_angle)
    rotated_y = translated_x * math.sin(radian_angle) + translated_y * math.cos(radian_angle)

    # Translate back to the original origin
    final_x = rotated_x + object_x
    final_y = rotated_y + object_y

    return final_x, final_y


class RectCollider2d:
    def __init__(self,offset_x,offset_y,width,height,trigger=False):
        self.offset_x=offset_x
        self.offset_y=offset_y
        self.width=width
        self.height=height
        self.Owner=None
        self.Executable="""
self.collides=True
self.RectCollider2d=i
self.get_rect=lambda self: self.RectCollider2d.ReturnQrectf()
def get_rect(self):
    return self.comp
      """

class RotateTowardsMouse:
    def __init__(self):
        self.Owner=None
        self.Executable="""
self.rtmSc='''
mousepos=self.gc.mouse_pos
x=mousepos.x()
y=mousepos.y()
startingpos= QPointF(self.pos_x+(self.image.width()/2),self.pos_y+(self.image.height()/2)).toPoint()
x -= startingpos.x()
y -= startingpos.y()
angle = math.degrees(math.atan2(y, x))
if angle <0:
    angle=angle+360


self.SpriteRenderer.rotation=angle
'''
self.up_funcs.append(self.rtmSc)
        """

class RotateForever:
    def __init__(self,step):
        self.Owner=None
        self.Executable=f"""
self.rtmSc='''
if self.SpriteRenderer.rotation+{step}>360:
    self.SpriteRenderer.rotation=0
self.SpriteRenderer.rotation=self.SpriteRenderer.rotation+{step}

'''
self.up_funcs.append(self.rtmSc)
        """
class SpawnEnemy:
    def __init__(self,cooldown,maxen):
        self.Owner=None
        self.Executable=f"""
self.time=0
self.rtmSc='''
self.time=self.time+16
if self.time>={cooldown}:
    enemyc=0
    for i in self.gc.mylist:
        if "enemy" in i.tags:
            enemyc=enemyc+1
    if enemyc<{maxen}:"""+"""
        self.enemy=GameObject(self.gc,random.randint(-700,2500),random.randint(-700,6500),tags=["enemy"],components=[SpriteRenderer("RedSq",1,rotation=0),AnimationState({"default":(50,["RedSq"]),"dead":(50,["RedSq","rsdead1","rsdead2"],"self.destroy()")}),RectCollider2d(15,15,55,55),RotateForever(4),followSlowly(random.choice([4,6]),self.gc.GetWithTag("player"),random.randint(2000,4000))])
        self.gc.add_GO(self.enemy)
        self.time=0
'''
self.up_funcs.append(self.rtmSc)
        """

class SpawnEnemy2:
    def __init__(self,cooldown,maxen):
        self.Owner=None
        self.Executable=f"""
self.time=0
self.rtmSc='''
self.time=self.time+16
if self.time>={cooldown}:
    enemyc=0
    for i in self.gc.mylist:
        if "enemy" in i.tags:
            enemyc=enemyc+1
    if enemyc<{maxen}:"""+"""
        self.enemy=GameObject(self.gc,random.randint(-700,2500),random.randint(-700,6500),tags=["enemy"],components=[SpriteRenderer("OrSq",2,rotation=0),AnimationState({"default":(50,["OrSq"]),"dead":(50,["OrSq","osdead1","osdead2"],"self.destroy()")}),RectCollider2d(40,40,90,90),RotateForever(4),followSlowly(random.choice([4,6]),self.gc.GetWithTag("player"),random.randint(2000,4000))])
        self.gc.add_GO(self.enemy)
        self.time=0
'''
self.up_funcs.append(self.rtmSc)
        """

class followmouse:
    def __init__(self):
        self.Owner=None
        self.Executable="""
self.rtmSc='''
mousepos=self.gc.mapToParent(self.gc.mouse_pos)
x=mousepos.x()
y=mousepos.y()
self.pos_x=x
self.pos_y=y
'''
self.up_funcs.append(self.rtmSc)
        """
class followSlowly:
    def __init__(self,step,go,refresh):
        self.Owner=None
        self.go=go
        self.Executable=f"""
self.following=i.go
self.pos=(i.go.pos_x,i.go.pos_y)
self.rtime=0
self.rtmSc='''
self.rtime=self.rtime+16
if self.get_rect(self).intersects(self.following.get_rect(self.following)):
    self.gc.WorldwideVars["health"]=self.gc.WorldwideVars["health"]-1
if self.rtime>={refresh}:
    self.pos=(self.following.pos_x+random.randint(-500,500),self.following.pos_y+random.randint(-500,500))
if self.pos_x<self.pos[0]:
    self.pos_x=self.pos_x+{step}+random.randint(0,4)
else:
    self.pos_x=self.pos_x-{step}-random.randint(0,4)
if self.pos_y<self.pos[1]:
    self.pos_y=self.pos_y+{step}+random.randint(0,4)
else:
    self.pos_y=self.pos_y-{step}-random.randint(0,4)
'''
self.up_funcs.append(self.rtmSc)
        """


class ShootAround:
    def __init__(self,lifetime):
        self.Owner=None
        extra="""

for i in self.mylist:
    if 'bullet' in i.tags:
        i.destroy()
for i in self.mylist:
    if 'bullet' in i.tags:
        i.destroy()
for i in self.mylist:
    if 'bullet' in i.tags:
        i.destroy()
for i in range(0,1):
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(4,5000,True,True,c=(-1,-1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(4,5000,True,True,c=(1,-1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(4,5000,True,True,c=(-1,1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(4,5000,True,True,c=(1,1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(5,5000,False,True,c=(1,1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(5,5000,True,False,c=(1,1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(5,5000,True,False,c=(-1,-1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
    e=GameObject(self,Owner.pos_x+30,Owner.pos_y+30,tags=['bullet','bullet'],components=[SpriteRenderer('xbullet',1),BMoveForward(5,5000,False,True,c=(-1,-1)),RectCollider2d(0,0,50,50),RotateForever(5)])
    self.mylist.append(e)
"""
        self.Executable=f"""

gc.kpe.append(OnClickListener(gc,self,Qt.Key_Space,'''{extra}\nself.GetWithTag("playerface").state="shoot"'''))
"""

class AnimationState:
    def __init__(self,states={},default_state="default"):
        self.Owner=None
        # {"name":("time between frames",[frames])}
        self.states=states
        self.stateFrame=0
        self.scale=0
        self.state=default_state
        self.Executable=f"""
self.state="default"
self.Animtime=0
self.AnimationState=i
self.AnimationState.scale=self.SpriteRenderer.scale
self.Updatearg='''
self.Animtime=self.Animtime+16
if self.state==self.AnimationState.state:
    p=self.AnimationState.states[self.state]
    if self.Animtime>=p[0]:
        can=len(p[1])
        if self.AnimationState.stateFrame+1==can:
            try:
                exec(p[2])
            except:
                pass
            self.AnimationState.stateFrame=0
        else:
            self.AnimationState.stateFrame=self.AnimationState.stateFrame+1
        sprite=QPixmap(p[1][self.AnimationState.stateFrame])
        sprite=sprite.scaled(int(sprite.width()*self.AnimationState.scale),int(sprite.height()*self.AnimationState.scale))
        self.SpriteRenderer.Image=sprite
        self.image=sprite
        self.Animtime=0
    else:
        pass
        
else:
    self.AnimationState.state=self.state
    self.AnimationState.stateFrame=0
    p=self.AnimationState.states[self.state]
    sprite=QPixmap(p[1][self.AnimationState.stateFrame])
    sprite=sprite.scaled(int(sprite.width()*self.AnimationState.scale),int(sprite.height()*self.AnimationState.scale))
    self.SpriteRenderer.Image=sprite
    self.image=sprite
    self.Animtime=0
'''
self.up_funcs.append("self.samp_func(self.Updatearg)")

        """

class RectCollider2d:
    def __init__(self,offset_x,offset_y,width,height):
        self.offset_x=offset_x
        self.offset_y=offset_y
        self.width=width
        self.height=height
        self.Owner=None
        self.Executable="""
self.collides=True
self.RectCollider2d=i
self.get_rect=lambda self: self.RectCollider2d.ReturnQrectf()
def get_rect(self):
    return self.comp
      """
    def ReturnQrectf(self):
        return QRectF(self.Owner.pos_x+self.offset_x,self.Owner.pos_y+self.offset_y,self.width,self.height)
    def proposeQrectf(self,x,y):
        return QRectF(x+self.offset_x,y+self.offset_y,self.width,self.height)
    
class SpriteRenderer:
    def __init__(self,Image,scale,rotation=0):
        self.originalImage=QPixmap(Image) 
        self.Image=self.originalImage.scaled(int(self.originalImage.width()*scale),int(self.originalImage.height()*scale))
        self.scale=scale
        self.srender=True
        self.Owner=None
        self.rotation=rotation
        self.Executable=f"""
self.SpriteRenderer=i
self.srender=True
self.image = i.Image
self.draw = lambda self, painter:  painter.drawPixmap(QPointF(self.pos_x, self.pos_y), self.image)

        """

class ZombieSpawner:
    def __init__(self,delayn,delayx,x,y):
        print(x)
        self.Owner=None
        self.Executable=f"""
self.ZmnSp=i
self.time=0
self.ScriptSpawn='''
self.time=self.time+16
if self.time>=random.randint({delayn}-(self.gc.WorldwideVars["curve"]*50),{delayx}-(self.gc.WorldwideVars["curve"]*50)):"""+"""
    self.time=0
    prefab=self.gc.Prefabs[f"Zombie{random.randint(1,4)}"]"""+F"""
    self.gc.Instantiate(prefab,{x},{y})
    print("spawned dead")
'''
self.up_funcs.append("self.samp_func(self.ScriptSpawn)")
        """

class AutoShoot:
    def __init__(self,checker,reloadtime,ammo,shotcd):
        self.Owner=None
        self.checker=checker.RectCollider2d
        self.Executable=f"""
self.Autoshoot=i
self.senser=i.checker
self.maxAmmo={ammo}
self.ammo={ammo}
self.reloadtime={reloadtime}
self.shotcd={shotcd}
self.time=0
self.reloading=False
self.AutoShootSc='''
ammo = self.ammo
self.time = self.time + 16

break_loop = False

if self.reloading:
    if self.time >= self.reloadtime:
        self.reloading = False
        self.time = 0
    

recti = self.senser.ReturnQrectf()
for rect in self.gc.mylist:
    if rect.collides:
        if rect != self.senser.Owner:
            if recti.intersects(rect.get_rect(rect)):
                if rect.tags[0] == "Enemy":
                    if self.reloading:
                        if self.time < self.reloadtime:
                            break
                        else:
                            self.reloading = False
                            print("hello")

                    if self.ammo == 0:
                        if not self.reloading:
                            print("reload")
                            self.reloading = True
                            self.ammo = self.maxAmmo
                            self.time = 0
                            break

                    if self.time < self.shotcd:
                        break
                    else:
                        if not self.reloading:
                            print(self.ammo, self.ammo - 1)
                            self.ammo = self.ammo - 1
                            self.time = 0
                            prefab = self.gc.Prefabs["bullet"]
                            self.gc.Instantiate(prefab, self.pos_x + 17, self.pos_y + 14)





'''
self.up_funcs.append("self.samp_func(self.AutoShootSc)")        
        """

class AutoKill:
    def __init__(self,sensor,ammo,cooldown,Damage):
        self.Owner=None
        self.checker=sensor.RectCollider2d
        self.Executable=f"""
self.time=0
self.ammo={ammo}
self.senser=i.checker
self.cdtime={cooldown}
self.AutoShootSc='''
self.time = self.time + 16

recti = self.senser.ReturnQrectf()
for rect in self.gc.mylist:
    if rect.collides:
        if rect != self.senser.Owner:
            if recti.intersects(rect.get_rect(rect)):
                if rect.tags[0] == "Enemy":
                    if self.time < self.cdtime:
                        break
                    else:
                        print("canshoot")
                        self.time=0
                        rect.Health=rect.Health-{Damage}
                        self.gc.Instantiate(self.gc.Prefabs["sniped"],rect.pos_x+10,rect.pos_y+10)
                        if rect.Health<=0:
                            self.gc.WorldwideVars["kills"]=self.gc.WorldwideVars["kills"]+1
                            self.gc.WorldwideVars["money"]=self.gc.WorldwideVars["money"]+rect.CASH
                            print("money",self.gc.WorldwideVars["money"])
                            rect.srender=False
                            self.gc.mylist.remove(rect)
                            rect.up_funcs=[]
                            rect.SpriteRenderer.Image=QPixmap("null.png")
                            del rect
                    
'''
self.up_funcs.append("self.samp_func(self.AutoShootSc)")                       
"""

class BulletAction:
    def __init__(self,penetration):
        self.Owner=None
        self.Executable=f"""
self.pene={penetration}
self.penetrated=0
self.targets=[]
self.BulletBehavior='''
recti=self.get_rect(self)
for rect in self.gc.mylist:
   if rect.collides:
        if rect != self:
            if recti.intersects(rect.get_rect(rect)):
                if rect.tags[0]=="Enemy":
                    if rect not in self.targets:
                        self.targets.append(rect)
                        self.penetrated=self.penetrated+1
                        rect.Health=rect.Health-1
                        rect.pos_x=int(rect.pos_x+rect.knockback)
                        rect.ActPosition=rect.ActPosition+rect.knockback
                        if rect.Health<=0:
                            self.gc.WorldwideVars["kills"]=self.gc.WorldwideVars["kills"]+1
                            self.gc.WorldwideVars["money"]=self.gc.WorldwideVars["money"]+rect.CASH
                            print("money",self.gc.WorldwideVars["money"])
                            rect.srender=False
                            self.gc.mylist.remove(rect)
                            rect.up_funcs=[]
                            rect.SpriteRenderer.Image=QPixmap("null.png")
                            del rect
                        if self.penetrated==self.pene:
                            self.srender=False
                            self.gc.mylist.remove(self)
                            self.up_funcs=[]
                            self.SpriteRenderer.Image=QPixmap("null.png")
                            del self
                            break
                    
'''
self.up_funcs.append("self.samp_func(self.BulletBehavior)")
        """

class MoveForward:
    def __init__(self,step,health,knockback,cash):
        self.Owner=None
        self.Executable=f"""
self.ForwardStep={step}
self.Health={health}
self.CASH={cash}
self.time=0
self.knockback={knockback}
self.MoveForwardSc='''
self.time=self.time+16
if self.time==16:
    self.ActPosition=self.pos_x
self.pos_x=int(self.ActPosition+self.ForwardStep)
self.ActPosition=self.ActPosition+self.ForwardStep'''
self.up_funcs.append("self.samp_func(self.MoveForwardSc)")
        """

class Health:
    def __init__(self,amnt,next):
        self.Owner=None
        
        self.Executable=f"""
self.next='''{next}'''
self.Healthcheck='''
self.enemylist=[]
player=self.gc.GetWithTag("player")

if player.get_rect(player).intersects(self.get_rect(self)):
    self.gc.WorldwideVars["health"]=self.gc.WorldwideVars["health"]+{amnt}"""+f"""
    exec(\"""{next}\""")
    self.destroy()
'''
self.up_funcs.append(self.Healthcheck)
"""

class BMoveForward:
    def __init__(self,step,lifetime,x,y,c):
        self.Owner=None
        
        self.Executable=f"""
self.z_index=-4
self.rotation=random.randint(0,360)
self.time=0
self.ForwardStep={step}
self.c=({c})
self.MoveForwardSc='''
self.enemylist=[]
for i in self.gc.mylist:
    if "enemy" in i.tags:
        self.enemylist.append(i)

for i in self.enemylist:
    if i.get_rect(i).intersects(self.get_rect(self)):
        i.state="dead"

if self.time==0:
    self.Actposition=(self.pos_x,self.pos_y)
ac=self.Actposition
e=math.radians(self.rotation)
e=1

if {y}:
    y=(math.sin(e)+(ac[1]+(random.randint({step},{step}))*self.c[0]))
else:
    y=self.pos_y
if {x}:
    x=(math.cos(e)+(ac[0]+(random.randint({step},{step}))*self.c[1]))
else:
    x=self.pos_x
if self.time>={lifetime}:
     self.srender=False
     self.gc.mylist.remove(self)
     self.up_funcs=[]
     self.SpriteRenderer.Image=QPixmap("null.png")
     del self
else:
    self.pos_x=x
    self.pos_y=y
    ac=(x,y)
    self.Actposition=ac
    self.pos_x=x
    self.pos_y=y
    self.time=self.time+16
'''
self.up_funcs.append("self.samp_func(self.MoveForwardSc)")
        """

class ShootOut:
    def __init__(self):
        self.Owner=None
        self.Executable="""
self.Shoot=False
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Space,"Owner.Shoot=True"))
self.SOsc=i
self.ShootOutSc='''
if self.Shoot==True:
    print("shoot") 
    self.Shoot=False
    prefab=self.gc.Prefabs["bullet"]
    self.gc.Instantiate(prefab,self.pos_x+17,self.pos_y+14)'''
self.up_funcs.append("self.samp_func(self.ShootOutSc)")
        
        """

class BulletMoveForever:
    def __init__(self,step,lifetime,max_spread):
        self.Owner=None
        self.Executable=f"""
self.Lifetime={lifetime}
self.time=0
self.Mfsc=i
self.spreadVal={max_spread}
self.sv=random.uniform(0.00,self.spreadVal)
self.ForwardStep={step}
self.spread=random.randint(10,12)
self.MoveForwardSc='''
self.time=self.time+16
if self.time>self.Lifetime:
    self.srender=False
    self.gc.mylist.remove(self)
    print("bye")
    self.up_funcs=[]
    self.SpriteRenderer.Image=QPixmap("null.png")
    print(len(self.gc.mylist))
    del self
else:
    
    if self.time ==16:
        self.ActHeight=self.pos_y
        self.ActPosition=self.pos_x
    if self.spread==0:
        self.pos_y=int(self.ActHeight+self.sv)
        self.ActHeight=self.ActHeight+self.sv
    else:
        self.pos_y=int(self.ActHeight-self.sv)
        self.ActHeight=self.ActHeight-self.sv
    self.pos_x=int(self.ActPosition+self.ForwardStep)
    self.ActPosition=self.ActPosition+self.ForwardStep
    
    if self.time+(16)>=self.Lifetime:
        print("almost dead")
        self.image=QPixmap("BulletEnd.png")
'''
self.up_funcs.append("self.samp_func(self.MoveForwardSc )")
        """

class CamFollow:
    def __init__(self):
        self.Owner=None
        self.Executable="""
self.CamFollowC=i
self.CamFollowSc='''
self.gc.camera_position=QPointF(-self.pos_x/2+700,-self.pos_y/2+700)
        '''
self.up_funcs.append("self.samp_func(self.CamFollowSc)")
        """

class dynamicZindex:
    def __init__(self):
        self.Owner=None
        self.Executable="""
        """

class FollowGameObject:
    def __init__(self,offx,offy,go):
        self.Owner=None
        self.go=go
        self.Executable=f"""
self.followGc=i.go
self.static_follow_offset=({offx},{offy})
self.follow_offset=(0,0)
self.FollowSc='''
self.pos_x=self.followGc.pos_x+self.static_follow_offset[0]+self.follow_offset[0]
self.pos_y=self.followGc.pos_y+self.static_follow_offset[1]+self.follow_offset[1]
'''
self.up_funcs.append(self.FollowSc)
"""

class PlayerMovement1:
    def __init__(self,step):
        self.Owner=None
        extra="""
poplist=[Qt.Key_Right,Qt.Key_Left,Qt.Key_Up,Qt.Key_Down]
for i in poplist:
    Owner.direction.pop(i,None)
"""
        self.Executable=f"self.step={step}"+f"""
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Left,'''{extra}Owner.direction[Qt.Key_Left] = [-Owner.step, 0]\nOwner.state="left"'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Right,'''{extra}Owner.direction[Qt.Key_Right] = [Owner.step, 0]\nOwner.state="right"'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Up,'''{extra}Owner.direction[Qt.Key_Up] = [0, -Owner.step]\nOwner.state="up"'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Down,'''{extra}Owner.direction[Qt.Key_Down] = [0, Owner.step]\nOwner.state="down"'''))
gc.kre.append(OnClickReleaseListener(gc,self,'''if event.key() in Owner.direction:\n del Owner.direction[event.key()]\n Owner.state="default"'''))
"""+"""
self.direction={}
self.PlayerMS='''
new_player_pos_x = self.pos_x
new_player_pos_y = self.pos_y
for dx, dy in self.direction.values():
    new_player_pos_x += dx
    new_player_pos_y += dy

# Calculate the new position without collision

proposed_rect = QRectF(new_player_pos_x+self.RectCollider2d.offset_x, new_player_pos_y+self.RectCollider2d.offset_y, self.RectCollider2d.width, self.RectCollider2d.height)

collided = False

for rect in self.gc.mylist:
   if rect.collides:
        if rect != self:
            if proposed_rect.intersects(rect.get_rect(rect)):
                collided = True
                break

if not collided:
    self.move(new_player_pos_x - self.pos_x, new_player_pos_y - self.pos_y)
if self.direction:
    self.gc.update()
    '''
#self.up_funcs.append(self.PlayerMS)
self.up_funcs.append("self.samp_func(self.PlayerMS )")

        """

class PlayerMovement:
    def __init__(self,step):
        self.Owner=None
        extra="""
poplist=[Qt.Key_Right,Qt.Key_Left,Qt.Key_Up,Qt.Key_Down]
for i in poplist:
    Owner.direction.pop(i,None)
"""
        self.Executable=f"self.step={step}"+f"""
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Left,'''{extra}Owner.direction[Qt.Key_Left] = [-Owner.step, 0]'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Right,'''{extra}Owner.direction[Qt.Key_Right] = [Owner.step, 0]'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Up,'''{extra}Owner.direction[Qt.Key_Up] = [0, -Owner.step]'''))
gc.kpe.append(OnClickListener(gc,self,Qt.Key_Down,'''{extra}Owner.direction[Qt.Key_Down] = [0, Owner.step]'''))
gc.kre.append(OnClickReleaseListener(gc,self,'''if event.key() in Owner.direction:\n del Owner.direction[event.key()]'''))
"""+"""
self.direction={}
self.PlayerMS='''
if self.gc.WorldwideVars["health"]<=0:
    self.gc.parent().execu(self.gc.parent().lose)
    self.capture=self.gc.grab()
    self.capture.save("output.png")
    self.gc.unpack()
new_player_pos_x = self.pos_x
new_player_pos_y = self.pos_y
for dx, dy in self.direction.values():
    new_player_pos_x += dx
    new_player_pos_y += dy

# Calculate the new position without collision

proposed_rect = QRectF(new_player_pos_x+self.RectCollider2d.offset_x, new_player_pos_y+self.RectCollider2d.offset_y, self.RectCollider2d.width, self.RectCollider2d.height)

collided = False
for rect in self.gc.mylist:
   if rect.collides:
        if rect != self:
            if proposed_rect.intersects(rect.get_rect(rect)):
                if "border" in rect.tags:
                    collided = True
                    break
if not collided:
    if new_player_pos_x-self.pos_x>0:
        self.SpriteRenderer.rotation=self.SpriteRenderer.rotation+10
    elif new_player_pos_x-self.pos_x<0:
        self.SpriteRenderer.rotation=self.SpriteRenderer.rotation-10
    self.move(new_player_pos_x - self.pos_x, new_player_pos_y - self.pos_y)
if self.direction:
    self.gc.update()
    '''
#self.up_funcs.append(self.PlayerMS)
self.up_funcs.append("self.samp_func(self.PlayerMS )")

        """



class Gravity:
    def __init__(self,speed,intensity):
        self.originalspeed=speed
        self.speed=speed
        self.intensity=intensity
        self.Owner=None
        pass
        self.Executable="""
self.GravComponent=i
self.PlayerGrav='''
proposed_rect = QRectF(
    self.pos_x + self.RectCollider2d.offset_x,
    self.pos_y + self.RectCollider2d.offset_y + self.GravComponent.speed,
    self.RectCollider2d.width,
    self.RectCollider2d.height
)
distance=0
collided = False
for rect in self.gc.mylist:
    if rect.collides and rect != self:
        if proposed_rect.intersects(rect.get_rect(rect)):
            collided = True
            self.GravComponent.speed=self.GravComponent.originalspeed
            break

if collided:
    self.move(0, distance)
else:
    self.move(0, self.GravComponent.speed)
    self.GravComponent.speed += self.GravComponent.intensity
    self.gc.update()
'''
self.up_funcs.append("self.samp_func(self.PlayerGrav )")
        """

class OnClickListener:
    def __init__(self,game_widget, owner,KeyCode,todo):
        self.KeyCode=KeyCode
        self.Owner=owner
        self.todo=todo

class OnClickReleaseListener:
    def __init__(self,game_widget, owner,todo):
        self.Owner=owner
        self.todo=todo

class GameWidget(QWidget):
    def __init__(self, parent, backgroundColor=Qt.white,colIm=None,awake="",upFunc=""):
        super().__init__(parent)
        #-- Lets set focus to the scene alone --#
        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()
        #-- Lets Innitiate our awake functions --#
        self.camera_position = QPointF(40, 40)
        pal = self.palette()
        pal.setColor(QPalette.Background, QColor(20,20,20))
        self.setAutoFillBackground(True)
        self.setPalette(pal)
        self.camera_width = 100  
        self.camera_height = 100
        self.WorldwideVars={}
        self.setMouseTracking(True)
        exec(awake)
        #-- Lets Make our Scene update --#
        self.updateFuncs=upFunc
        self.uc_scripts=[]
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_game)
        self.timer.start(16)
        self.mylist=[]
        self.mouse_pos=QPoint()
        self.kpe=[]
        self.kre=[]
        self.ui=[]
        self.Prefabs={}
        self.scale_factor=3.0
    def GetWithTag(self,string):
        for i in self.mylist:
            if string in i.tags:
                return i
    def unpack(self):
        self.kpe=[]
        self.kre=[]
        for i in self.ui:
            i.setParent(None)
            i.deleteLater()
        for i in self.mylist:
            i.timer.stop()
            i.up_funcs=[]
        for i in self.mylist:
            i.destroy()
        self.deleteLater()
    
    def paintEvent(self, event):
        self.mylist=sorted(self.mylist,key=lambda x: x.z_index)
        painter = QPainter(self)
        painter.setBackground(QColor(255,255,255))
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QBrush(QColor(255,255,255,50)))
        for i in self.mylist:
            if i.srender:
                if i.global_coordinate:
                    painter.translate(i.pos_x+(i.image.width()/2),i.pos_y+(i.image.height()/2))
                    painter.rotate(i.SpriteRenderer.rotation)
                    
                    painter.translate(-(i.pos_x+(i.image.width()/2)),-(i.pos_y+(i.image.height()/2)))
                    i.draw(i,painter)
                else:
                    painter.translate(i.pos_x+(i.image.width()/2),i.pos_y+(i.image.width()/2))
                    painter.rotate(i.SpriteRenderer.rotation)
                    i.draw(i,painter)
                painter.resetTransform()
                painter.translate(self.camera_position.x()*(self.scale_factor*2), self.camera_position.y()*(self.scale_factor*2))
                painter.scale(self.scale_factor,self.scale_factor)
            if i.collides:
                #painter.drawRect(i.get_rect(i))
                pass
            painter.rotate(0)

        pass
        
        painter.setBrush(QBrush(Qt.NoBrush))
        painter.setPen(Qt.red)
    def update_game(self):
        #--Lets trigger our Update functions--#
        exec(self.updateFuncs)
        #--Lets actually update the scene--#
        self.setFocus()
        self.update()
    def add_GO(self,obj):
        self.mylist.append(obj)
        self.mylist=sorted(self.mylist,key=lambda x: x.z_index)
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

    def Instantiate(self,prefab,x,y):
        Prefab=eval(prefab)
        Prefab.pos_x=x
        Prefab.pos_y=y
        self.add_GO(Prefab)
    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        self.mouse_pos = event.pos()/self.scale_factor
        self.mouse_pos.setX(self.mouse_pos.x())
        self.mouse_pos.setY(self.mouse_pos.y())
        return super().mouseMoveEvent(event)

class GameObject(QWidget):
    def __init__(self,gc:GameWidget,pos_x, pos_y,components=[],tags=[],gcr=True):
        super().__init__()
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.z_index=1
        self.up_funcs=[]
        self.tags=tags
        self.global_coordinate=gcr
        self.collides=False
        self.srender=False
        
        self.timer = QTimer()
        self.components=components
        self.gc=gc
        for i in components:
            i.Owner=self
            try:
                exec(i.Executable)
            except Exception as e:
                print(e)
                pass
        self.timer.timeout.connect(self.update)
        self.timer.start(16)
        


    def move(self, dx, dy):
        self.pos_x += dx
        self.pos_y += dy
    def samp_func(self,x):
        try:
            exec(x)
        except Exception as e:
            print(e)
            pass
    def update(self):
        for x in self.up_funcs:
            try:
                exec(x)
            except Exception as e:
                print(e)
                pass
    def destroy(self):
        if self.srender:
            self.srender=False
            
            self.SpriteRenderer.Image=QPixmap("null.png")
        self.tags=[]
        self.gc.mylist.remove(self)
        self.up_funcs=[]
        del self

class UI(QLabel):
    def __init__(self,parent,gc:GameWidget,pos_x, pos_y,components=[],tags=[],image=None):
        super().__init__(parent=parent)
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.z_index=1
        self.up_funcs=[]
        gc.ui.append(self)
        self.tags=tags
        
        self.collides=False
        self.srender=False
        
        self.timer = QTimer()
        self.components=components
        for i in components:
            i.Owner=self
            try:
                exec(i.Executable)
            except Exception as e:
                print(e)
                pass
        self.timer.timeout.connect(self.update)
        self.timer.start(16)
        self.gc=gc
        
        self.move(self.pos_x,self.pos_y)
        if image:
            self.setPixmap(image)
            self.setGeometry(QRect(self.pos_x,self.pos_y,self.pixmap().width(),self.pixmap().height()))
        else:
            r=self.geometry()
            self.setGeometry(QRect(self.pos_x,self.pos_y,r.width(),r.height()))
            
       
        self.onpress=""
        
    def mousePressEvent(self, evnt: QMouseEvent):
        exec(self.onpress)
        pass

    def move(self, dx, dy):
        self.pos_x += dx
        self.pos_y += dy
    def samp_func(self,x):
        try:
            exec(x)
        except Exception as e:
            print(e)
            pass
    def update(self):
        for x in self.up_funcs:
            try:
                
                self.adjustSize()
                exec(x)
            except Exception as e:
                print(e)
                pass


def autotile(arrays):
    yval = -1
    cells = []
    output = []
    for y in arrays:
        yval = yval + 1
        count = -1
        output.append([])
        for x in y:
            count = count + 1
            neighbors = [True, True, True, True, True, True, True, True,True]
            # up, down, left, right, up-left, up-right, down-left, down-right

            # up
            if x==0:
                neighbors[8]=False

            if yval == 0:
                neighbors[0] = False
            elif arrays[yval - 1][count] == 1:
                neighbors[0] = True
            else:
                neighbors[0] = False

            # up-left
            if yval == 0 or count == 0:
                neighbors[4] = False
            elif arrays[yval - 1][count - 1] == 1:
                neighbors[4] = True
            else:
                neighbors[4] = False

            # left
            if count == 0:
                neighbors[2] = False
            elif arrays[yval][count - 1] == 1:
                neighbors[2] = True
            else:
                neighbors[2] = False

            # down-left
            if yval == len(arrays) - 1 or count == 0:
                neighbors[5] = False
            elif arrays[yval + 1][count - 1] == 1:
                neighbors[5] = True
            else:
                neighbors[5] = False

            # right
            if count == len(y) - 1:
                neighbors[3] = False
            elif arrays[yval][count + 1] == 1:
                neighbors[3] = True
            else:
                neighbors[3] = False

            # up-right
            if yval == 0 or count == len(y) - 1:
                neighbors[6] = False
            elif arrays[yval - 1][count + 1] == 1:
                neighbors[6] = True
            else:
                neighbors[6] = False

            # down
            if yval == len(arrays) - 1:
                neighbors[1] = False
            elif arrays[yval + 1][count] == 1:
                neighbors[1] = True
            else:
                neighbors[1] = False

            # down-right
            if yval == len(arrays) - 1 or count == len(y) - 1:
                neighbors[7] = False
            elif arrays[yval + 1][count + 1] == 1:
                neighbors[7] = True
            else:
                neighbors[7] = False

            output[yval].append(neighbors)
    return output

def RuleMatch(rule, reality):
    # Check if the rule and reality have the same length
    if len(rule) != len(reality):
        return False

    for i in range(len(rule)):
        # Check each character in the rule and reality
        if rule[i] == 'f' and reality[i] == 't':
            # If 'f' in the rule but 'T' in reality, it's a mismatch
            return False
        elif rule[i] == 't' and reality[i] == 'f':
            # If 't' in the rule but 'F' in reality, it's a mismatch
            return False

    # All characters match, so it's a match
    return True
