from entities.entity import Entity
from systems import controls as INP
from systems.common import normalize

class Player(Entity):
    def ready(self) -> None:
        self.sprite.add_image("assets/img/player/kirby/gba/idle.png","idle",allow_xflip=True)
        self.sprite.add_image("assets/img/player/kirby/gba/walk_strip10.png","walk",10,allow_xflip=True)

        self.sprite.set_image("idle")

        self.sprite.offset_y = -16

        self.speed:float = self.tiles_per_second(1.5)

        self.x = 160
        self.y = 90

        self.anim_timer:float = 0.0

        self.direction:int = 1
        print("apple")

    def process(self, delta: float) -> None:
        xi:float = float(INP.is_pressed(INP.KEYS.RIGHT)) - float(INP.is_pressed(INP.KEYS.LEFT))
        yi:float = float(INP.is_pressed(INP.KEYS.DOWN)) - float(INP.is_pressed(INP.KEYS.UP))

        #print("Input:",xi,yi)

        self.vx = xi * self.speed
        self.vy = yi * self.speed

        #print("Velocity:",self.vx,self.vy)

        self.move_and_slide(delta)

        #print("Position:",self.x,self.y)

        direction:int = normalize(xi)
        if direction and direction != self.direction:
            self.direction = direction
            xflip:bool = False if direction == 1 else True
            self.sprite.flip(xflip,update=False)

        if not xi:
            self.sprite.set_image("idle")
            return

        self.sprite.set_image("walk")
        self.anim_timer += delta
        if self.anim_timer >= 0.3:
            self.anim_timer -= 0.3
            self.sprite.add_frame()