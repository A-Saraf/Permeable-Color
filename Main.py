import pygame
import random
import os

#To initiate pygame
pygame.init()

#To initiate music
pygame.mixer.init()

#Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
PURPLE = (255, 0, 255)

#Random Color
COLORS = [CYAN, YELLOW, PURPLE, GREEN, BLUE]

#Images
BG = pygame.image.load("Background.png")
HOME = pygame.image.load("Home.png")
GAMEOVER = pygame.image.load("Game over.png")
RULES = pygame.image.load("Rules.png")

#Screen
screen_width = 900
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

#Title
pygame.display.set_caption("The Color Game")
pygame.display.update()

#Game Variables
exit_game = False
game_over = False
ball_x = 443
ball_y = 570
ball_vel = 10
ball_right_vel = 0
ball_left_vel = 0
fps = 30
Game_vel = 3
X_POS_B1 = 0
Y_POS_B1 = 0
NewY_POS_B1 = 0
Length = int(screen_width/5)
Breadth = 10
color_index = random.randint(0, 4)
font = pygame.font.Font("freesansbold.ttf", 20)

clock = pygame.time.Clock()

class Rectangle:
    def __init__(self):
        self.length = Length
        self.breadth = Breadth
        self.x = 0
        self.y = 0
        self.speed = Game_vel

    def update(self):
        self.y += self.speed

    def draw(self):
        Rect1 = pygame.draw.rect(screen, BLUE, [self.x, self.y, self.length, self.breadth])
        Rect2 = pygame.draw.rect(screen, GREEN, [self.x + int(screen_width/5), self.y, self.length, self.breadth])
        Rect3 = pygame.draw.rect(screen, YELLOW, [self.x + int(screen_width/5)*2, self.y, self.length, self.breadth])
        Rect4 = pygame.draw.rect(screen, CYAN, [self.x + int(screen_width/5)*3, self.y, self.length, self.breadth])
        Rect5 = pygame.draw.rect(screen, PURPLE, [self.x + int(screen_width/5)*4, self.y, self.length, self.breadth])

#Rules function
def Rules():
    font = pygame.font.Font("freesansbold.ttf", 50)
    exit_game = False
    while not exit_game:

        screen.blit(RULES, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    Welcome()

        pygame.display.update()
        clock.tick(30)

#Welcoming user function
def Welcome():
    font = pygame.font.Font("freesansbold.ttf", 50)
    exit_game = False
    while not exit_game:

        screen.blit(HOME, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    main()
                elif event.key == pygame.K_r:
                    Rules()

        pygame.display.update()
        clock.tick(30)

#Game Loop
def main():
    #Colors
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    BLUE = (0, 0, 255)
    GREEN = (0, 255, 0)
    CYAN = (0, 255, 255)
    YELLOW = (255, 255, 0)
    PURPLE = (255, 0, 255)

    #Ball Colors
    COLORS = [CYAN, YELLOW, PURPLE, GREEN, BLUE]

    #Screen Dimensions
    screen_width = 900
    screen_height = 600

    #Game Variables
    global exit_game, game_over, Score, font
    exit_game = False
    game_over = False
    ball_x = 443
    ball_y = 570
    ball_vel = 10
    ball_right_vel = 0
    ball_left_vel = 0
    fps = 30
    Game_vel = 3
    color_index = random.randint(0, 4)
    Score = 0
    font = pygame.font.Font("freesansbold.ttf", 40)

    #Background Music
    BGM = pygame.mixer.Sound("Color_game_bgm.mp3")
    BGM.play(-1)

    #Opening Hiscore file
    with open("hiscore.txt", "r") as f:
        hiscore = f.read()

    #Lists to store rectangles
    rectangles = []
    
    # Function to add a new rectangle
    def add_rectangles():
        rectangles.append(Rectangle())

    #Initial Rectangle
    add_rectangles()

    while not exit_game:
        if game_over:
            screen.blit(GAMEOVER, (0, 0))
            text = font.render("Score : " + str(Score), True, WHITE)
            textRect = text.get_rect()
            textRect.center = (450, 320)
            screen.blit(text, textRect)

            continue_txt = font.render("To Continue : Press Enter", True, GREEN)
            textRect = continue_txt.get_rect()
            textRect.center = (450, 400)
            screen.blit(continue_txt, textRect)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                    pygame.quit()
                if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            Welcome()           

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                    pygame.quit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        ball_right_vel = ball_vel
                        ball_left_vel = 0

                    if event.key == pygame.K_LEFT:
                        ball_left_vel = -ball_vel
                        ball_right_vel = 0

            ball_x += ball_right_vel
            ball_x += ball_left_vel

            if ball_x <= 27 or ball_x >= (screen_width - 27):
                game_over = True
                OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                BGM.stop()
                OVER.play()
                ball_left_vel = 0
                ball_right_vel = 0
        

            screen.blit(BG, (0, 0))
            Ball = pygame.draw.circle(screen, COLORS[color_index], [ball_x, ball_y], 15)

            # Update and draw all rectangles
            for rect in rectangles:
                rect.update()
                rect.draw()

                # Check if the rectangle has reached a certain height
                if rect.y == screen_height//2:
                    add_rectangles()
            
                if rect.y == screen_height:
                    color_index = (color_index + 1) % len(COLORS)
                    Score += 1

                    POINT = pygame.mixer.Sound("Ting_Sound.mp3")
                    POINT.play()

                if ball_x > 0 and ball_x < int(screen_width/5) and ball_y == rect.y and not COLORS[color_index] == BLUE:
                    game_over = True
                    OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                    BGM.stop()
                    OVER.play()
                if ball_x > int(screen_width/5) and ball_x < int(screen_width/5)*2 and ball_y == rect.y and not COLORS[color_index] == GREEN:
                    game_over = True
                    OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                    BGM.stop()
                    OVER.play()
                if ball_x > int(screen_width/5)*2 and ball_x < int(screen_width/5)*3 and ball_y == rect.y and not COLORS[color_index] == YELLOW:
                    game_over = True
                    OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                    BGM.stop()
                    OVER.play()
                if ball_x > int(screen_width/5)*3 and ball_x < int(screen_width/5)*4 and ball_y == rect.y and not COLORS[color_index] == CYAN:
                    game_over = True
                    OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                    BGM.stop()
                    OVER.play()
                if ball_x > int(screen_width/5)*4 and ball_x < screen_width and ball_y == rect.y and not COLORS[color_index] == PURPLE:
                    game_over = True
                    OVER = pygame.mixer.Sound("Bonk_Sound_effect.mp3")
                    BGM.stop()
                    OVER.play()

            #Checking if hiscore is broke
            if Score > int(hiscore):
                with open("hiscore.txt", "w") as f:
                    f.write(str(Score))
                    hiscore = Score

            #Printing the score and hiscore
            font2 = pygame.font.Font("freesansbold.ttf", 20)
            score_txt = font2.render("Score : " + str(Score) + "  HI : " + str(hiscore), True, WHITE)
            textRect = score_txt.get_rect()
            textRect.center = (750, 50)
            screen.blit(score_txt, textRect)         

            #Boundaries
            pygame.draw.rect(screen, RED, [0, 0, 7, screen_height])
            pygame.draw.rect(screen, RED, [(screen_width - 7), 0, 7, screen_height])

        pygame.display.update()
        clock.tick(fps)

Welcome()

