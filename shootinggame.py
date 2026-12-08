import pgzrun,random
WIDTH,HEIGHT=700,700
dm=Actor("hi.png")
dm.pos=100,100

def draw():
    screen.fill(0)
    dm.draw()


def on_mouse_down(pos):
    if dm.collidepoint(pos):
        dm.x=random.randint(50,WIDTH-50)
        dm.y=random.randint(50,HEIGHT-50)

pgzrun.go()
