import random
import sys
import pygame
import red

pygame.init()

white = (255, 255, 255)
black = (0, 0, 0)

width = 1280
height = 720

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Flappy Mario")

backgroundimg = pygame.image.load("background.png")
backgroundimg = pygame.transform.scale(backgroundimg, (width, height))

playerImage = pygame.image.load("mario.png")
playerImage = pygame.transform.scale(playerImage, (80, 80))
player_rect = playerImage.get_rect(topleft=(200, 300))

pipeImage = pygame.image.load("Mario_pipe.png")
pipe_width = 120
pipe_top_height = 500
pipe_bottom_height = 500

playerXPosition = 200
playerYPosition = 300

playerYSpeed = 0
gravity = 0.5
jump_strength = -10

pipeXPosition = width
pipe_gap = 220
pipe_speed = 6

topPipeHeight = random.randint(100, 350)
bottomPipeY = topPipeHeight + pipe_gap

top_pipe_rect = pygame.Rect(pipeXPosition, 0, pipe_width, topPipeHeight)
bottom_pipe_rect = pygame.Rect(pipeXPosition, bottomPipeY, pipe_width, height - bottomPipeY)

score = 0
font = pygame.font.SysFont(None, 60)

def player(x, y):
    screen.blit(playerImage, (x, y))

def pipes(x, topHeight, bottomY):
    top_pipe_flipped = pygame.transform.flip(pipeImage, False, True)
    top_pipe_scaled = pygame.transform.scale(top_pipe_flipped, (pipe_width, topHeight))
    screen.blit(top_pipe_scaled, (x, 0))

    bottom_height = height - bottomY
    bottom_pipe_scaled = pygame.transform.scale(pipeImage, (pipe_width, bottom_height))
    screen.blit(bottom_pipe_scaled, (x, bottomY))

def show_score():
    score_text = font.render("Score: " + str(score), True, white)
    screen.blit(score_text, (20, 20))

def crash():
    if player_rect.colliderect(top_pipe_rect):
        return True
    if player_rect.colliderect(bottom_pipe_rect):
        return True
    if playerYPosition <= 0 or playerYPosition >= height - 80:
        return True
    return False

clock = pygame.time.Clock()

def game_over(window_x=None):
    #create font object
    my_font = pygame.font.SysFont('times new roman', 50)

    #create a text surface for the text to be drawn on
    game_over_surface = my_font.render('GAME OVER. Your Score is: ' + str(score), True, red)

    #create a rectangle for the text
    game_over_rect = game_over_surface.get_rect()

    #set the position of the text rectangle
    game_over_rect.midtop = (window_x/2, window_y/4)

    #blit to draw the text on screen
    game_window.blit(game_over_surface, game_over_rect)
    pygame.display.flip()

    time.sleep(10) #use to pause the game for this amount of time
    pygame.quit()
    quit()

running = True
while running:
    screen.blit(backgroundimg, (0, 0))
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                playerYSpeed = jump_strength

    # Mario and player movement
    playerYSpeed += gravity
    playerYPosition += playerYSpeed

    player_rect.x = playerXPosition
    player_rect.y = playerYPosition

    # pipe movement
    pipeXPosition -= pipe_speed

    # reset pipe
    if pipeXPosition <= -pipe_width:
        pipeXPosition = width
        topPipeHeight = random.randint(100, 350)
        bottomPipeY = topPipeHeight + pipe_gap
        score += 1

    # update collision rectangles
    top_pipe_rect.x = pipeXPosition
    top_pipe_rect.y = 0
    top_pipe_rect.width = pipe_width
    top_pipe_rect.height = topPipeHeight

    bottom_pipe_rect.x = pipeXPosition
    bottom_pipe_rect.y = bottomPipeY
    bottom_pipe_rect.width = pipe_width
    bottom_pipe_rect.height = height - bottomPipeY

    # draw everything
    player(playerXPosition, playerYPosition)
    pipes(pipeXPosition, topPipeHeight, bottomPipeY)
    show_score()

    if crash():
        pygame.quit()
        sys.exit()

    pygame.display.update()