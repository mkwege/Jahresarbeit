import pygame
import constants

pygame.init()
delta_time = 0

screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
clock = pygame.time.Clock()

def main():
    running = True
    pygame.display.set_caption("Mondlandung")
    clock = pygame.time.Clock()

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")

        pygame.draw.circle(screen, "red", player_pos, 40)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            player_pos.y = player_pos.y * 0.99
        if keys[pygame.K_s]:
            player_pos.y = player_pos.y * 1.01
        if keys[pygame.K_d]:
            player_pos.x = player_pos.x * 1.01
        if keys[pygame.K_a]:
            player_pos.x = player_pos.x * 0.99
        if keys[pygame.K_ESCAPE]:
            running = False

        #APPLY GRAVITY

        pygame.display.flip()

        delta_time = clock.tick(constants.FPS) / 1000

main()
