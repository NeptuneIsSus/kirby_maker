import math

def check_collision(a,b):
    """Checks whether two hitboxes overlap"""
    return (
        a.l < b.r and
        a.r > b.l and
        a.b < b.t and
        a.t > b.b
    )

def resolve_axis(entity, level, amount:int, axis:str):

    if axis == "x":
        entity.x += amount
    else:
        entity.y += amount

    tile_size = level.tile_size

    left = math.floor(entity.x / tile_size)
    right = math.floor(
        (entity.x + entity.width - 0.001) / tile_size
    )

    bottom = math.floor(entity.y / tile_size)
    top = math.floor(
        (entity.y + entity.height - 0.001) / tile_size
    )

    for tx in range(left, right + 1):
        for ty in range(bottom, top + 1):

            if not level.is_tile_solid(tx, ty):
                continue

            if axis == "x":
                if amount > 0:
                    entity.x = tx * tile_size - entity.width
                elif amount < 0:
                    entity.x = (tx + 1) * tile_size

                entity.vx = 0

            else:
                if amount > 0:
                    entity.y = ty * tile_size - entity.height
                elif amount < 0:
                    entity.y = (ty + 1) * tile_size
                    entity.grounded = True

                entity.vy = 0