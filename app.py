import pyglet

from pyglet.window import key

from entity.player import Player
import world.tiles as world

window = pyglet.window.Window(
    width=1280,
    height=720,
    caption="Kirby Maker",
    resizable=False,
    vsync=True
)

canvas = pyglet.image.Texture.create(
    240,160
)

keys = key.KeyStateHandler()
window.push_handlers(keys)

player = Player()
tiles = world.Tilemap()
level = world.World(tiles)

@window.event
def on_draw():
    window.clear()

    player.draw()

def update(dt):
    player.process(dt, keys, level)

pyglet.clock.schedule_interval(update, 1/60)

pyglet.app.run()