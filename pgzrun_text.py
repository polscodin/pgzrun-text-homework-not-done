import pgzrun

WIDTH = 1000
HEIGHT = 1000


def draw():
    #P
    screen.draw.circle((100,200),30,"blue")
    screen.draw.line((70, 200), (70,300 ), "blue")

    #G
    screen.draw.circle((270,200),30,"blue")
    screen.draw.line((300, 200), (300,300 ), "blue")
    screen.draw.line((270, 300), (300,300 ), "blue")

    #Z
    screen.draw.line((500,600), (470,570), "blue")



pgzrun.go()