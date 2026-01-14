import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from logger import log_state, log_event
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver} \nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    game_clock = pygame.time.Clock()
    dt = 0

    # Group to hold all the objects that can be updated
    updatable = pygame.sprite.Group()

    # Group to hold all the objects that can be drawn
    drawable = pygame.sprite.Group()

    # Add the Player class to the updatable and drawable groups before the player object instance is created
    Player.containers = (updatable, drawable)

    # instantiate a Player object
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    # create new sprite group for the asteroids
    asteroids = pygame.sprite.Group() 
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)


    # GAME LOOP STARTS HERE
    while True:
     # update the state to logs 
        log_state()

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        # Compute delta time
        dt = game_clock.tick(60)/1000
        
        # Update game state (player, enemies, etc.) 
        updatable.update(dt)

        # check for collisions and end the game if the player collides with an asteroid
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # Clear the screen       
        screen.fill("black")

       # Draw to the screen 
        for obj in drawable:
            obj.draw(screen)
        
        # Flip to the next frame like a flip book
        pygame.display.flip()
     

        

if __name__ == "__main__":
    main()
