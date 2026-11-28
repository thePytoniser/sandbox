import pygame
import init

def grid_real(xy):
    try:
        infos = pygame.display.Info()
        wh = (infos.current_w, infos.current_h)
    except:
        wh = (800, 600)

    x = xy[0] * init.values.grid_ratio
    y = xy[1] * init.values.grid_ratio

    x0 = wh[0] / 2
    y0 = wh[1] / 2

    x = (x0 + x)
    y = (y0 - y)
    print(x, y)

    return (x, y)


def real_grid(xy):
    try:
        infos = pygame.display.Info()
        wh = (infos.current_w, infos.current_h)
    except:
        wh = (800, 600)

    x = xy[0]
    y = xy[1]

    x0 = wh[0] / 2
    y0 = wh[1] / 2

    x = (x - x0) / init.values.grid_ratio
    y = (y0 - y) / init.values.grid_ratio
    print(x, y)
    return (x, y)
