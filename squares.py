import pgzrun
from random import randint

WIDTH = 300
HEIGHT = 300
TITLE = "Changing rectangles"

def draw():
    screen.clear()
    screen.fill("black")
    
    r = randint(20, 250)
    g = randint(20, 250)
    b = randint(30, 255)
    
    width = WIDTH
    height = HEIGHT - 200

    for i in range(10):
        box = Rect((0, 0), (width, height))
        box.center = (150, 150)
        screen.draw.rect(box, (r, g, b))
        
        width -= 10
        height += 10

pgzrun.go()