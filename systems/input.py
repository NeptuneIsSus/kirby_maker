from pyglet.window import key

def get_input(keys,key_name:str):
    match key_name:
        case "left":
            return keys[key.LEFT]
        case "right":
            return keys[key.RIGHT]
        case "jump":
            return keys[key.UP]
        case _:
            print(f"<!!> No keybind under name \"{key_name}\" <!!>")
            return -1