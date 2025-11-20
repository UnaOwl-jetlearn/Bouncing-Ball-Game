import pgzrun

WIDTH = 800
HEIGHT = 500

score = 0
speedx = 2
speedy = 2

ball = Actor("ball.png")
ball.pos = (400,50)
bat = Rect((200,450),(150,50))


def update():
    global speedx,speedy

    ball.x += speedx
    ball.y += speedy
    if keyboard.right:
        bat.x += 5
    if keyboard.left:
        bat.x += -5
    
    if ball.right > WIDTH:
      speedx = -speedx
    if ball.left < 0:
        speedx = -speedx
    if ball.colliderect(bat):
        speedy = -speedy
    if ball.top < 0:
      speedy = -speedy


def draw():
    screen.fill("lightblue")
    ball.draw() 
    screen.draw.filled_rect((bat), color = "blue")


pgzrun.go()
