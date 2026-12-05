from pygame import Surface, image, Rect

class Sprite:
    def __init__(self, name="untitled sprite", centered:bool=True) -> None:
        self.x:float = 0.0
        self.y:float = 0.0

        self.img:Surface
        self.sheet:Surface

        self.frame:int = 0
        self.max_frame:int = 1
        self.fx:int = 1
        self.fy:int = 1

        self.frame_w:int
        self.frame_h:int
        self.centered:bool = centered

        self.full_w:int
        self.full_h:int

        self.name:str

    def set_image(self, file:str, x_frames:int=1, y_frames:int=1):
        self.max_frame = x_frames * y_frames
        self.fx = x_frames
        self.fy = y_frames

        if self.max_frame < 1:
            self.max_frame = 1
            print(f"<!!> Sprite: \"{self.name}\" was given an image with invalid frames ({x_frames}x{y_frames}) <!!>")

        if self.max_frame == 1:
            self.img = image.load(file)
            self.frame_w, self.frame_h = self.img.get_size()
            return

        self.sheet = image.load(file)
        
        self.full_w, self.full_h = self.sheet.get_size()

        self.frame_w = self.full_w // x_frames
        self.frame_h = self.full_h // y_frames

        self.set_frame(0)

    def set_frame(self,value:int):
        if self.max_frame == 1:
            return

        self.frame = value % self.max_frame

        x:int = self.frame % self.fx
        y:int = self.frame // self.fx

        rect = Rect(
            x * self.frame_w,
            y * self.frame_h,
            self.frame_w,
            self.frame_h
        )

        self.img = self.sheet.subsurface(rect)

    def add_frame(self,value:int):
        self.set_frame(self.frame + value)

    def draw(self, screen:Surface):
        a,b = self.x, self.y
        if self.centered:
            a += self.frame_w / 2
            b += self.frame_h / 2
            
        x = round(a)
        y = round(b)
        position = (x,y)
        screen.blit(self.img, position)