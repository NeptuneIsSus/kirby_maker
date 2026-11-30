from pyglet import sprite, image
from systems.collision import resolve_axis
from systems.input import get_input as input
from world.tiles import World

gravity:float = 500

def sign(x) -> int:
    return (x > 0) - (x < 0)

class Entity:

    def __init__(self,default_sprite:str,sprite_bounds:tuple[int,int]) -> None:
        self.sprite = sprite.Sprite(
            image.load(f"assets/img/{default_sprite}.png"),
            x=sprite_bounds[0],
            y=sprite_bounds[1]
        )

        self.x = 48
        self.y = 48

        self.width = 16
        self.height = 16

        self.vx = 0
        self.vy = 0

        self.grounded = False

    def process(self, delta:float, world:World) -> None: # Activates every frame

        # Gravity
        global gravity
        self.vy -= gravity * delta

        # Apply Velocities
        resolve_axis(
            self, world, 
            round(self.vx * delta),
            "x"
        )
        resolve_axis(
            self, world, 
            round(self.vy * delta),
            "y"
        )

        # Detect if on ground
        if False:
            self.grounded = True

    def draw(self):
        self.sprite.x = self.x
        self.sprite.y = self.y

        self.sprite.draw()