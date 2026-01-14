import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from logger import log_state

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

        # Clear the screen       
        screen.fill("black")

       # Draw to the screen 
        for obj in drawable:
            obj.draw(screen)
        
        # Flip to the next frame like a flip book
        pygame.display.flip()
     

        

if __name__ == "__main__":
    main()
