import pygame
import constants

pygame.init()

def main():
    running = True
    screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
    pygame.display.set_caption("Mondlandung")
    clock = pygame.time.Clock()

    while running:
        clock.tick(constants.FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


main()
