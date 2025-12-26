import pygame
from constants import *
from logger import log_state
from logger import log_event
import player
import asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot


def main():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time = pygame.time.Clock()
    dt = 0
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    asteroid_field = AsteroidField()
    ship = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while(1):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for roid in asteroids:
            if roid.collides_with(ship):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for bullet in shots:
                if roid.collides_with(bullet):
                    log_event("asteroid_shot")
                    roid.split()
                    bullet.kill()
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = (time.tick(60))/1000


if __name__ == "__main__":
    main()
