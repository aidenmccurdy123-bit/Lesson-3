import pgzrun
from random import randint

WIDTH = 500
HIGHT = 500
TITLE = "Good shot"

message = ""

Alien = Actor("Alien")

def draw():
    screen.clear()
    screen.fill(color = (0, 0, 150))
    Alien.draw()
    screen.draw.text(message, center = (400, 10), fontsize = 30)

def place_alien():
    Alien.x = randint(50, 450)
    Alien.y = randint(50, 450)

def on_mouse_down(pos):
    global message
    if Alien.collidepoint(pos):
        message = "good shot"
        place_alien()
    else:
        message = "you missed"

place_alien()
pgzrun.go()