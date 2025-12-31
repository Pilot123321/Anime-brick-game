import pygame
import pygame as pg


pg.display.set_caption("anime brick game")
size = (1280, 720)
screen = pg.display.set_mode(size)
clock = pg.time.Clock()
bg = pygame.image.load('bg.png')
bg = pg.transform.scale(bg, (1280, 720))

meguminImg = pg.image.load('megumin.png')
meguminImg = pg.transform.scale(meguminImg, (200, 50))
meguminRect = meguminImg.get_rect()
meguminRect.center = [640, 700]

boundRect = pg.Rect(0, 0, 200, 50)
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    keys = pg.key.get_pressed()
    if (keys[pg.K_LEFT] or keys[pg.K_a]) and meguminRect.left > 0:
        meguminRect.x -= 6
    if (keys[pg.K_RIGHT] or keys[pg.K_a]) and meguminRect.right < 1280:
        meguminRect.x += 6


    screen.fill((0, 0, 0))
    screen.blit(bg, (0,0))
    screen.blit(meguminImg, meguminRect)
    boundRect.center = meguminRect.center

    outline = pg.draw.rect(screen, (227, 149, 149) ,boundRect, 5)
    pg.display.flip()
    clock.tick(60)
pg.quit()
