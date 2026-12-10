from pygame import Surface, image, Rect, transform
import json
from systems import camera
from systems.common import SCREEN_SIZE

loaded_sheets:dict[str,dict[str,dict]] = dict()

animation_fps:float = 1/60

class Sprite:
    def __init__(self, name="untitled sprite", centered:bool=True, offset_x:int=0, offset_y:int=0, flip_x:bool=False, flip_y:bool=False) -> None:
        global loaded_sheets

        self.name:str = name
        self.current_sheet:str = ""
        
        self.x:float = 0.0
        self.y:float = 0.0

        self.img:Surface

        self.sheet:Surface
        self.xsheet:Surface|None = None
        self.ysheet:Surface|None = None
        self.ssheet:Surface|None = None

        loaded_sheets[self.name] = dict()

        self.frame:int = 0
        self.max_frame:int = 1
        self.fx:int = 1
        self.fy:int = 1

        self.frame_w:int = 0
        self.frame_h:int = 0

        self.offset_x,self.offset_y = offset_x,offset_y
        self.centered:bool = centered

        self.flip_x, self.flip_y = flip_x, flip_y

        self.full_w:int = 0
        self.full_h:int = 0

        self.timer:float = 0.0
        self.anim_data:dict
        self.anim_index:int = 0
        self.anim_progress:int = 0
        self.anim_framing:list[int]

    def set_image(self, name:str, hard_set:bool=False):
        global loaded_sheets

        if not name in loaded_sheets[self.name]:
            print(f"<!!> No sheet/image found with name '{name}' <!!>")
            return

        if (not hard_set) and (name == self.current_sheet):
            return

        self.current_sheet = name

        grab:dict = loaded_sheets[self.name][name]

        self.max_frame = grab["frames"]
        self.fx, self.fy = grab["sheet_dimensions"]
        self.full_w,self.full_h = grab["sheet_size"]
        self.frame_w,self.frame_h = grab["frame_size"]

        self.sheet = grab["img"]
        self.xsheet = grab["xflip"]
        self.ysheet = grab["yflip"]
        self.ssheet = grab["sflip"]

        self.anim_data = grab["anim_data"]
        self.anim_index = 0
        self.anim_progress = 0

        if "framing" in self.anim_data:
            self.anim_framing = self.anim_data["framing"]
        else:
            self.anim_framing = []

        self.set_frame(0)

    def add_image(self, file:str, name:str|None=None, x_frames:int=1, y_frames:int=1, allow_xflip:bool=False, allow_yflip:bool=False) -> None:
        global loaded_sheets
        
        if name is None:
            name = file
            print(f"<!!> No name was given, defaulting sheet name to filepath ({file}) <!!>")

        if name in loaded_sheets[self.name]:
            print(f"<!!> Refused to add {file} as a sheet because it tried replacing an already existing sheet ({name}) <!!>")
            return

        sheet_dimensions:tuple[int,int] = (x_frames, y_frames)
        frames:int = x_frames * y_frames

        if frames < 1:
            frames = 1
            sheet_dimensions = (1,1)
            print(f"<!!> Sprite: \"{self.name}\" was given an image with invalid frames ({x_frames}x{y_frames}) <!!>")

        img:Surface = image.load(f"{file}.png")
        xflip:Surface|None = None
        yflip:Surface|None = None
        sflip:Surface|None = None

        sheet_size:tuple[int,int] = img.get_size()

        fw:int = sheet_size[0] // sheet_dimensions[0]
        fh:int = sheet_size[1] // sheet_dimensions[1]

        frame_size:tuple[int,int] = (fw,fh)

        if allow_xflip:
            xflip = transform.flip(img,True,False)
        if allow_yflip:
            yflip = transform.flip(img,False,True)
        if allow_xflip and allow_yflip:
            sflip = transform.flip(img,True,True)

        anim_data:dict
        with open(f"{file}.json","r") as f:
            anim_data = json.load(f)

        loaded_sheets[self.name][name] = {
            "img":img,
            "xflip":xflip,
            "yflip":yflip,
            "sflip":sflip,
            "frames":frames,
            "sheet_dimensions":sheet_dimensions,
            "sheet_size":sheet_size,
            "frame_size":frame_size,
            "anim_data":anim_data
        }

        #print(loaded_sheets)

    def set_frame(self,value:int):
        sheet:Surface|None
        if self.flip_x and self.flip_y:
            sheet = self.ssheet
            #print("sheet set to unflipped")
        elif self.flip_x:
            sheet = self.xsheet
            #print("sheet set to x flipped")
        elif self.flip_x:
            sheet = self.ysheet
            #print("sheet set to y flipped")
        else:
            sheet = self.sheet
            #print("sheet set to both flipped")

        if sheet is None:
            print(f"<!!> {self.current_sheet}'s current state (flip x:{self.flip_x},flip y:{self.flip_y}) came out as None <!!>")
            return
        
        if self.max_frame == 1:
            self.img = sheet
            return

        self.frame = value % self.max_frame

        x:int = self.frame % self.fx
        y:int = self.frame // self.fx

        if self.flip_x: x = self.fx - 1 - x
        if self.flip_y: y = self.fy - 1 - y

        rect = Rect(
            x * self.frame_w,
            y * self.frame_h,
            self.frame_w,
            self.frame_h
        )

        self.img = sheet.subsurface(rect)

    def add_frame(self,value:int=1):
        self.set_frame(self.frame + value)

    def flip(self,flip_x:bool|None=None,flip_y:bool|None=None, update:bool=True) -> None:
        if not flip_x is None:
            if self.xsheet is None:
                print(f"<!!> {self.current_sheet} isn't allowed to flip horizontally, cancelling operation <!!>")
                return
            self.flip_x = flip_x
        
        if not flip_y is None:
            if self.ysheet is None:
                print(f"<!!> {self.current_sheet} isn't allowed to flip vertically, cancelling operation <!!>")
                return
            self.flip_y = flip_y

        #print(f"set to flip x:{flip_x} y:{flip_y}")

        if update:
            self.set_frame(self.frame)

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

        screen.blit(self.img, position)

    def process(self, delta:float):
        if self.anim_data["type"] == "still":
            return

        global animation_fps
        self.timer += delta
        if self.timer < animation_fps:
            return

        while self.timer >= animation_fps:
            self.anim_progress += 1
            self.timer -= animation_fps

        frame:int = self.frame
        while self.anim_progress >= self.anim_framing[self.anim_index]:
            frame += 1
            self.anim_progress -= self.anim_framing[self.anim_index]
            self.anim_index = (self.anim_index + 1) % self.max_frame

        if frame != self.frame:
            self.set_frame(frame)

class Entity:
    def __init__(self, x:float=0, y:float=0, name:str="untitled_sprite") -> None:
        self.sprite:Sprite = Sprite(name=name)
        self.x:float = x
        self.y:float = y

        self.vx:float = 0
        self.vy:float = 0

        self.relevancy_radius:tuple[int,int] = (16,16)
        self.stays_relevant:bool = False
        self.is_relevant:bool

        self.ready()

    def draw(self, screen:Surface) -> None:
        self.sprite.x,self.sprite.y = self.get_local_position()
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

    def get_local_position(self) -> tuple[int,int]:
        return (round(self.x) - camera.x, round(self.y) - camera.y)

    def check_relevancy(self) -> bool:
        if self.stays_relevant:
            return True
        
        x,y = self.get_local_position()

        if x - self.relevancy_radius[0] < 0:
            return False
        if y - self.relevancy_radius[1] < 0:
            return False

        if x + self.relevancy_radius[0] > SCREEN_SIZE[0]:
            return False
        if y + self.relevancy_radius[1] > SCREEN_SIZE[1]:
            return False
        
        return True