from pygame import Surface, image, Rect

class Sprite:
    def __init__(self, name="untitled sprite", centered:bool=True, offset_x:int=0, offset_y:int=0, flip_h:bool=False, flip_v:bool=False) -> None:
        self.x:float = 0.0
        self.y:float = 0.0

        self.img:Surface
        self.sheet:Surface

        self.sheets:dict[str,dict] = dict()

        self.frame:int = 0
        self.max_frame:int = 1
        self.fx:int = 1
        self.fy:int = 1

        self.frame_w:int = 0
        self.frame_h:int = 0

        self.offset_x,self.offset_y = offset_x,offset_y
        self.centered:bool = centered

        self.flip_h, self.flip_v = flip_h, flip_v
        self.flipped:bool = False

        self.full_w:int = 0
        self.full_h:int = 0

        self.name:str = name
        self.current_sheet:str = ""

    def set_image(self, name:str, hard_set:bool=False):
        if not name in self.sheets:
            print(f"<!!> No sheet/image found with name '{name}' <!!>")
            return

        if (not hard_set) and (name == self.current_sheet):
            return

        self.current_sheet = name

        grab:dict = self.sheets[name]

        self.max_frame = grab["frames"]
        self.fx, self.fy = grab["sheet_dimensions"]
        self.full_w,self.full_h = grab["sheet_size"]
        self.frame_w,self.frame_h = grab["frame_size"]

        self.sheet = grab["img"]
        self.set_frame(0)

    def add_image(self, file:str, name:str|None=None, x_frames:int=1, y_frames:int=1) -> None:
        if name is None:
            name = file
            print(f"<!!> No name was given, defaulting sheet name to filepath ({file}) <!!>")

        if name in self.sheets:
            print(f"<!!> Refused to add {file} as a sheet because it tried replacing an already existing sheet ({name}) <!!>")
            return

        sheet_dimensions:tuple[int,int] = (x_frames, y_frames)
        frames:int = x_frames * y_frames

        if frames < 1:
            frames = 1
            sheet_dimensions = (1,1)
            print(f"<!!> Sprite: \"{self.name}\" was given an image with invalid frames ({x_frames}x{y_frames}) <!!>")

        img = image.load(file)

        sheet_size:tuple[int,int] = img.get_size()

        fw:int = sheet_size[0] // sheet_dimensions[0]
        fh:int = sheet_size[1] // sheet_dimensions[1]

        frame_size:tuple[int,int] = (fw,fh)

        self.sheets[name] = {
            "img":img,
            "frames":frames,
            "sheet_dimensions":sheet_dimensions,
            "sheet_size":sheet_size,
            "frame_size":frame_size
        }

    def set_frame(self,value:int):
        if self.max_frame == 1:
            self.img = self.sheet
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

    def add_frame(self,value:int=1):
        self.set_frame(self.frame + value)

    def draw(self, screen:Surface):
        a,b = self.x, self.y
        a += self.offset_x
        b += self.offset_y
        if self.centered:
            a -= self.frame_w / 2
            b -= self.frame_h / 2
            
        x = round(a)
        y = round(b)
        position = (x,y)

        if self.flip_h or self.flip_v:
            pass
        else:
            img = self.img

        screen.blit(img, position)

class Entity:
    def __init__(self, x:float=0, y:float=0) -> None:
        self.sprite:Sprite = Sprite()
        self.x:float = x
        self.y:float = y

        self.vx:float = 0
        self.vy:float = 0

        self.ready()

    def draw(self, screen:Surface) -> None:
        self.sprite.x = round(self.x)
        self.sprite.y = round(self.y)
        self.sprite.draw(screen)

    def process(self, delta:float) -> None:
        pass

    def ready(self) -> None:
        pass

    def move_and_slide(self, delta:float):
        self.x += self.vx * delta
        self.y += self.vy * delta

    def tiles_per_second(self,tiles:float) -> float:
        return tiles * 16