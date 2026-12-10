SCREEN_SIZE:tuple[int,int] = (240,160)

def normalize(x:int|float) -> int:
    return int(x > 0) - int(x < 0)