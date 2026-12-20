import pygame
import constants

# Pygame initialisieren
pygame.init()
delta_time = 0

# Fenster erstellen und Startposition festlegen
screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
clock = pygame.time.Clock()

def main():
    running = True
    pygame.display.set_caption("Mondlandung")
    clock = pygame.time.Clock()

    # Hauptschleife
    while running:

        # Ereignisse abfragen (z. B. Fenster schließen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Hintergrund zeichnen
        screen.fill("black")

        # Spieler als Kreis darstellen
        pygame.draw.circle(screen, "red", player_pos, 40)

        # Tasteneingaben auslesen
        keys = pygame.key.get_pressed()

        # Bewegung mit WASD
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

        # Schwerkraft anwenden

        # Bildschirm aktualisieren
        pygame.display.flip()

        # Zeit seit dem letzten Frame berechnen
        delta_time = clock.tick(constants.FPS) / 1000

main()
