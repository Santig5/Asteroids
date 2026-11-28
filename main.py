from logging import log
import pygame
from constants import PLAYER_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
import player, asteroid, asteroidfield, shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    # Sprite Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # Group Containers
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, updatable, drawable)
    # Entity Instantiation
    my_asteroidfield = asteroidfield.AsteroidField()
    my_player = player.Player(x, y, PLAYER_RADIUS)

    while True:
        log_state()
        screen.fill("black")
        dt = clock.tick(60) / 1000
        for updatable_sprite in updatable:
            updatable_sprite.update(dt)
        for asteroid_instance in asteroids:
            if asteroid_instance.collides_with(my_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot_instance in shots:
                if asteroid_instance.collides_with(shot_instance):
                    log_event("asteroid_shot")
                    asteroid_instance.split()
                    shot_instance.kill()
        for drawable_sprite in drawable:
            drawable_sprite.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return




if __name__ == "__main__":
    main()
