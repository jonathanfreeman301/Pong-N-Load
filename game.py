import pygame as p
import playervscomputer
import playervsplayer

p.init()
width = 1280
height = 720
screen = p.display.set_mode((width, height))
p.display.set_caption("Pong N Load")

black = (0,0,0)
white = (255,255,255)
gray = (120, 120, 120)
font = p.font.Font(None, 100)
smallfont = p.font.Font(None, 30)

janitor = p.image.load("assets/janitor.png")
janitor2 = p.image.load("assets/flipped janitor.png")
locklet = p.image.load("assets/locklet.png")
locklet2 = p.image.load("assets/flipped locklet.png")
shadow_ball = p.image.load("assets/shadow_ball.png")
paperclip = p.image.load("assets/paperclip.png")

def start_menu():
    screen.fill(black)
    title = font.render("PONG N LOAD", True, white)
    msg1 = smallfont.render("Press 1 for Player vs Computer", True, gray)
    msg2 = smallfont.render("Press 2 for Player vs Player", True, gray)
    screen.blit(title, (width//2 - title.get_width()//2, 250))
    screen.blit(msg1, (width//2 - msg1.get_width()//2, 350))
    screen.blit(msg2, (width//2 - msg2.get_width()//2, 400))
    p.display.flip()

    while True:
        for event in p.event.get():
            if event.type == p.QUIT:
                return None
            if event.type == p.KEYDOWN:
                if event.key == p.K_1:
                    return 1
                if event.key == p.K_2:
                    return 2

game = start_menu()
if not game:
    p.quit()
if game == 1:
    playervscomputer.playerVsComp()
if game == 2:
    playervsplayer.playerVsPlayer()
