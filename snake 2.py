import pygame, sys, random
from pygame.locals import *

pygame.init()
pygame.mixer.init()
mainClock = pygame.time.Clock()

#  Window 
WINDOWWIDTH = 1000
WINDOWHEIGHT = 600
windowSurface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Snake Game - Wrap Mode')

# Colors 
WHITE = (255,255,255)
GREEN = (0, 180, 0)
RED = (200, 0, 0)
BLACK=(0,0,0)

# Settings 
BLOCK = 20
MOVESPEED = 20
FPS = 10

# Directions
UP = (0, -BLOCK)
DOWN = (0, BLOCK)
LEFT = (-BLOCK, 0)
RIGHT = (BLOCK, 0)
direction = RIGHT


pickup_sound = pygame.mixer.Sound('pickup.wav')
gameover_sound = pygame.mixer.Sound('gameover.wav')

font1 = pygame.font.SysFont('papyrus', 32)
font2= pygame.font.SysFont('papyrus', 20)

game_started=False
gameAbout=False


#  Snake 
snake = [
    pygame.Rect(200, 200, 20, 20),
    pygame.Rect(180, 200, 20, 20),
    pygame.Rect(160, 200, 20, 20)
]
#  Food
def new_food():
    return pygame.Rect(
        random.randrange(0, WINDOWWIDTH, BLOCK),
        random.randrange(0, WINDOWHEIGHT, BLOCK),
        BLOCK, BLOCK
    )

food = new_food()


#  Game Loop

#score
score=0

def gameover():
    a=font1.render('gameover', True, BLACK)
    s=font1.render(f'score:{score}', True, BLACK)
    windowSurface.blit(a, (150, 200))
    windowSurface.blit(s, (10,40))
def startMenu():
    a=font1.render('Welcome to my game!', True, BLACK)
    s=font1.render('press (enter) to start game', True, BLACK)
    b=font1.render('press (esc)to exit', True, BLACK)
    d=font1.render('press (A) to learn about us!', True, BLACK)
    windowSurface.fill(WHITE)

    windowSurface.blit(a, (100, 100))
    windowSurface.blit(s, (100,150))
    windowSurface.blit(b, (100,200))
    windowSurface.blit(d, (100,250))
    pygame.display.update()
def aboutUs():
    a=font1.render('This game was made by Sarina in 2026!', True, BLACK)
    b=font1.render('press (B) to go back to menu.', True, BLACK)
    windowSurface.fill(WHITE)
    windowSurface.blit(a, (100, 100))
    windowSurface.blit(b, (100,150))
    pygame.display.update()

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        if event.type == KEYDOWN:
            if event.key== K_RETURN:
                if game_started==False and gameAbout==False:
                    game_started=True
            if event.key == K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key== K_a:
                if game_started== False:
                    gameAbout=True
            if event.key==K_b:
                if gameAbout:
                    gameAbout= False

            if game_started:
                if event.key == K_UP and direction != DOWN:
                    direction = UP
                elif event.key == K_DOWN and direction != UP:
                    direction = DOWN
                elif event.key == K_LEFT and direction != RIGHT:
                    direction = LEFT
                elif event.key == K_RIGHT and direction != LEFT:
                    direction = RIGHT
    if not game_started and gameAbout==False:
        startMenu()
        continue
    elif gameAbout:
        aboutUs()
        continue
        
    
    # Move snake
    new_head = snake[0].copy()
    new_head.move_ip(direction)

    #  Wrap Around Logic
    if new_head.left < 0:
        new_head.left = WINDOWWIDTH - BLOCK
    elif new_head.right > WINDOWWIDTH:
        new_head.left = 0
    elif new_head.top < 0:
        new_head.top = WINDOWHEIGHT - BLOCK
    elif new_head.bottom > WINDOWHEIGHT:
        new_head.top = 0

    snake.insert(0, new_head)

    # Eat food
    if snake[0].colliderect(food):
        pickup_sound.play()
        food = new_food()
        score= score+1
    else:
        snake.pop()

    # Collision with itself
    if snake[0] in snake[1:]:
        windowSurface.fill(WHITE)
        gameover()
        pygame.display.update()
        gameover_sound.play()
        pygame.time.wait(5000)
        pygame.quit()
        sys.exit()

    # Draw

    windowSurface.fill(WHITE)
    s=font2.render(f'SCORE={score}', True, (0,0,0))
    windowSurface.blit(s, (10,10))
    pygame.draw.rect(windowSurface, RED, food)

    for block in snake:
        pygame.draw.rect(windowSurface, GREEN, block)

    pygame.display.update()
    mainClock.tick(FPS)
