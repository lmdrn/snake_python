import pygame
from pygame.locals import *
import random
import os

pygame.init()

GAME_ON = True
GAME_OVER = False

WIDTH = 400
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Super cool snake")
speed = 20
size = 20
x = (WIDTH // 2) // size * size
y = (HEIGHT // 2) // size * size

white = (255, 255, 255)
red = (136, 8, 8)
green = (121, 212, 133)
light_green = (23, 107, 34)

try :
    food_img = pygame.image.load(os.path.join('pomme.png')).convert_alpha()
    food_asset = pygame.transform.scale(food_img, (size, size))
    snake_img = pygame.image.load(os.path.join('snake.png')).convert_alpha()
    snake_asset = pygame.transform.scale(snake_img, (size, size))
    head_img = pygame.image.load('head.png').convert_alpha()
    head_asset = pygame.transform.scale(head_img, (size, size))
    USING_ASSETS = True
except:
    USING_ASSETS = False
    print("ERROR")

direction = (0, 0)
snake_body = [(x, y)]
score = 0

def get_rand_food_pos():
    food_pos_x = random.randint(0, (WIDTH - size) // size) * size
    food_pos_y = random.randint(0, (HEIGHT - size) // size) * size
    return (food_pos_x, food_pos_y)

food_position = get_rand_food_pos()

def draw_snake(snake_body):
    for segment in snake_body:
        pygame.draw.rect(screen, green, (segment[0], segment[1], size, size))

def draw_food(food_position):
    pygame.draw.rect(screen, red, (food_position[0], food_position[1], size, size))

def show_score(score):
    font = pygame.font.SysFont("Arial", 22)
    value = font.render("Score: " + str(score), True, white)
    screen.blit(value, [10, 10])

def game_fail():
    font = pygame.font.SysFont("Arial", 22)
    text = font.render("Game Over", True, white)
    text2 = font.render("Press R to Restart", True, white)
    screen.blit(text, [WIDTH // 3, HEIGHT // 2.2])
    screen.blit(text2, [WIDTH // 3, HEIGHT // 2.5])
    pygame.display.flip()
    pygame.time.delay(2500)

def reset_game():
    x_start = (WIDTH // 2) // size * size
    y_start = (HEIGHT // 2) // size * size
    return (0, 0), [(x_start, y_start)], get_rand_food_pos(), False

direction, snake_body, food_position, GAME_OVER = reset_game()

clock = pygame.time.Clock()
fps = 8

last_direction = direction
while GAME_ON:
    for event in pygame.event.get():
        if event.type == QUIT:
            GAME_ON = False
        if event.type == KEYDOWN :
            if event.key == K_q or event.key == K_ESCAPE:
                GAME_ON = False
            if not GAME_OVER:
                if event.key == K_LEFT and last_direction != (speed, 0):
                    direction = (-speed, 0)
                elif event.key == K_RIGHT and last_direction != (-speed, 0):
                    direction = (speed, 0)
                elif event.key == K_UP and last_direction != (0, speed):
                    direction = (0, -speed)
                elif event.key == K_DOWN and last_direction != (0, -speed):
                    direction = (0, speed)
            else:
                if event.key == K_r:
                    direction, snake_body, food_position, GAME_OVER = reset_game()
                    last_direction = direction
    if not GAME_OVER:
        if direction != (0, 0):
            last_direction = direction
            head_x, head_y = snake_body[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
                GAME_OVER = True
            elif new_head in snake_body:
                GAME_OVER = True
            else:
                snake_body.insert(0, new_head)
                if new_head == food_position:
                    score += 1
                    food_position = get_rand_food_pos()
                else:
                    snake_body.pop()
    screen.fill(light_green)
    if GAME_OVER:
        game_fail()
    else:
        if USING_ASSETS:
            screen.blit(food_asset, (food_position[0], food_position[1]))
            for segment in snake_body[1:]:
                screen.blit(snake_asset, (segment[0], segment[1]))
            head_pos = snake_body[0]
            screen.blit(head_asset, (head_pos[0], head_pos[1]))
        else:
            draw_food(food_position)
            draw_snake(snake_body)
            show_score(score)
    pygame.display.flip()
    clock.tick(fps)
pygame.quit()