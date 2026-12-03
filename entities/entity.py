from pygame import Surface, image

class Sprite:
    def __init__(self) -> None:
        self.x:int = 0
        self.y:int = 0

        self.img:Surface

    def set_image(self, file):
        pass

    def draw(self, screen:Surface):
        pass