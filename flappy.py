import pygame
from pygame.locals import *
import random

pygame.init()

#screen things
screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("Flap Flap Fly")
time = pygame.time.Clock()
fps = 60
bg = pygame.image.load("assets/bg.png")
font = pygame.font.SysFont("Bauhaus 93", 60)
yellow = (255, 255, 0)

#game variables
scroll_speed = 4
fly = False
game_over = False
pipe_gap = 200
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency
score = 0
passed_pipe = False

def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))

def reset_game():
    global fly, game_over, score, passed_pipe, last_pipe
    pipe_group.empty()
    phai.rect.center = (100, 400)
    phai.velocity = 0
    fly = False
    game_over = False
    score = 0
    passed_pipe = False
    last_pipe = pygame.time.get_ticks() - pipe_frequency

class Bird():
    def __init__(self, x, y):
        self.image = pygame.image.load("assets/bird.png")
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.velocity = 0
        self.clicked = False

    def update(self):
        if fly:
            self.velocity += 1
            if self.velocity > 7:
                self.velocity = 7
            if self.rect.bottom < 780:
                self.rect.y += int(self.velocity)
        
        if fly and not game_over:
            if pygame.key.get_pressed()[K_SPACE] and not self.clicked:
                self.clicked = True
                self.velocity = -10
        
            if not pygame.key.get_pressed()[K_SPACE]:
                self.clicked = False

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("assets/pipe.png")
        self.image = pygame.transform.scale(self.image, (100, 500))
        self.rect = self.image.get_rect()
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = (x, y - int(pipe_gap / 2))
        if position == -1:
            self.rect.topleft = (x, y + int(pipe_gap / 2))

    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()

phai = Bird(100, 400)

pipe_group = pygame.sprite.Group()

run = True
while run:
    time.tick(fps)

    screen.blit(bg, (0,0))
    screen.blit(phai.image, phai.rect)
    phai.update()
    pipe_group.draw(screen)

    if len(pipe_group) > 0:
        if phai.rect.left > pipe_group.sprites()[0].rect.left and not passed_pipe\
            and phai.rect.right < pipe_group.sprites()[0].rect.right:
            passed_pipe = True
        if passed_pipe and phai.rect.left < pipe_group.sprites()[0].rect.left:
            score += 1
            passed_pipe = False

    draw_text(str(score), font, yellow, 270, 10)

    if game_over:
        draw_text("GAME OVER", font, yellow, 130, 350)
        draw_text("Spasi untuk restart", pygame.font.SysFont("Bauhaus 93", 30), yellow, 150, 430)

    for pipe in pipe_group:
        if phai.rect.colliderect(pipe.rect):
            game_over = True

    if phai.rect.bottom >= 780 or phai.rect.top <= 0:
        game_over = True
        fly = False

    if not game_over and fly:
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(-100, 100)
            bottom_pipe = Pipe(600, 400 + pipe_height, -1)
            top_pipe = Pipe(600, 400 + pipe_height, 1)
            pipe_group.add(bottom_pipe)
            pipe_group.add(top_pipe)
            last_pipe = time_now

        pipe_group.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN and not fly and not game_over:
            if event.key == K_SPACE:
                fly = True
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == K_SPACE:
                reset_game()

    pygame.display.update()

pygame.quit()