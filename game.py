import pygame
import convert

def run(screen):
    xy = convert.grid_real((0, 1))
    pygame.draw.circle(screen, "red", xy, 10)
    xy = convert.grid_real((0, 0))
    pygame.draw.circle(screen, "blue", xy, 10)
    print(convert.real_grid(xy))