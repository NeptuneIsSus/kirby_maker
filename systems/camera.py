from systems.common import SCREEN_SIZE

x:int = 0
y:int = 0

def follow(target):
    global x, y
    x = round(target.x - (SCREEN_SIZE[0] / 2))
    y = round(target.y - (SCREEN_SIZE[1] / 2))