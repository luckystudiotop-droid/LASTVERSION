from pygame import *
import sys



# Кольори
PURPLE = (142, 36, 108)
ORANGE = (225, 108, 68)
BLUE = (85, 118, 201)
WHITE = (255, 255, 255)

BUTTONS = ["ПОЧАТИ", "НАЛАШТУВАННЯ", "ВИХІД"]

class Button:
    def __init__(self, text, font, width, height, pos, round_top=False, round_bottom=False):
        self.text = text
        self.font = font
        self.width = width
        self.height = height
        self.pos = pos
        self.round_top = round_top
        self.round_bottom = round_bottom
        self.rect = Rect(pos[0], pos[1], width, height)

