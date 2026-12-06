from entities.entity import Entity, Sprite
from systems import controls as INP

class Player(Entity):
    def ready(self) -> None:
        self.sprite.set_image("assets/img/player/kirby/gba/idle.png")
        self.sprite.offset_y = -16

        self.speed:float = self.tiles_per_second(1.5)

        self.x = 160
        self.y = 90

    def process(self, delta: float) -> None:
        xi:float = float(INP.is_pressed(INP.KEYS.RIGHT)) - float(INP.is_pressed(INP.KEYS.LEFT))
        yi:float = float(INP.is_pressed(INP.KEYS.DOWN)) - float(INP.is_pressed(INP.KEYS.UP))

        #print("Input:",xi,yi)

        self.vx = xi * self.speed
        self.vy = yi * self.speed

        #print("Velocity:",self.vx,self.vy)

        self.move_and_slide(delta)

        #print("Position:",self.x,self.y)