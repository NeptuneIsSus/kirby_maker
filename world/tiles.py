class Tilemap:

    def __init__(self) -> None:
        self.main_layer = {
            (0,0): 1,
            (1,0): 1,
            (2,0): 1,
            (3,0): 1,
            (4,0): 1,
            (4,1): 1,
            (4,2): 1
        }

class World:

    def __init__(self,tilemap:Tilemap):
        self.tile_size = 16

        self.tiles = tilemap.main_layer

    def is_tile_solid(self,x,y,direction="y-"):
        return (x,y) in self.tiles