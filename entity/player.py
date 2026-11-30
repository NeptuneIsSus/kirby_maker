from pyglet import sprite, image
from systems.collision import resolve_axis
from systems.input import get_input as input
from world.tiles import World
from entity.entity import Entity

def sign(x) -> int:
    return (x > 0) - (x < 0)

class Player(Entity):

    def __init__(self) -> None:
        super().__init__("player/kirby/gba/idle",(16,48))

        self.x = 200
        self.y = 100

        self.speed = 80
        self.gravity = 500
        self.jump_strength = 200

    def control(self, keys): # Input logic for player

        # Gets inputs
        h_axis = int(input(keys,"right")) - int(input(keys,"left"))
        jump_key = input(keys,"jump")

        print(input(keys,"left"))
        print(h_axis)

        # Walking
        if h_axis:
            self.vx = self.speed * sign(h_axis)

        # Jumping
        if jump_key == 2 and self.grounded:
            self.vx = self.jump_strength
            self.grounded = False

    def process(self, delta:float, keys, world:World) -> None: # Activates every frame

        # Inputs
        self.control(keys)

        print(input(keys,"left"))

        super().process(delta,world)