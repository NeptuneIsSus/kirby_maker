import pygame
from enum import Enum

class KEYS(Enum):
    LEFT = "left"
    RIGHT = "right"
    UP = "up"
    DOWN = "down"
    JUMP = "jump"
    ATTACK = "attack"
    GUARD = "guard"
    FRIEND = "friend"
    PAUSE = "pause"
    SELECT = "select"

keybinds = {
    KEYS.LEFT: pygame.K_LEFT,
    KEYS.RIGHT: pygame.K_RIGHT,
    KEYS.UP: pygame.K_UP,
    KEYS.DOWN: pygame.K_DOWN,

    KEYS.JUMP: pygame.K_z,
    KEYS.ATTACK: pygame.K_x,
    KEYS.GUARD: pygame.K_LSHIFT,
    KEYS.FRIEND: pygame.K_c,

    KEYS.PAUSE: pygame.K_s,
    KEYS.SELECT: pygame.K_a
}

inputs = {
    action: False for action in keybinds
}

previous_inputs = {}

def update():
    keys = pygame.key.get_pressed()

    for action, key in keybinds.items():
        was_pressed = inputs[action]
        is_pressed = keys[key]

        previous_inputs[action] = was_pressed
        inputs[action] = is_pressed

def is_pressed(action: KEYS):
    return inputs.get(action, False)

def just_pressed(action: KEYS):
    return inputs[action] and not previous_inputs[action]

