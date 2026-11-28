import pgzrun
import random
WIDTH=600
HEIGHT=400
a=Actor("galaga")
a.x=(300)
a.y=(330)
def draw():
    screen.fill("red")
    a.draw()
pgzrun.go()