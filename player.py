import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_SPEED, PLAYER_TURN_SPEED, SHOT_RADIUS
from shot import Shot


class Player(CircleShape):

    def __init__(self, x,y):
        super().__init__(x,y, PLAYER_RADIUS)
        
        self.rotation = 0
        self.shoot_cooldown = 0
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius/1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.shoot_cooldown -= dt

        keys = pygame.key.get_pressed()

        # rotate the character left
        if keys[pygame.K_a]:
            self.rotate(-dt)
        
        # rotate the character right
        if keys[pygame.K_d]:
            self.rotate(dt)
        
        # move the character "forward"
        if keys[pygame.K_w]:
            self.move(dt)

        # move the character "backward"
        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        # start with a unit vector pointing straight up from (0, 0) to (0, 1)
        unit_vector = pygame.Vector2(0, 1)
        
        # rotate the unit vector by the player's rotation so they're both pointing the same direction 
        rotated_vector = unit_vector.rotate(self.rotation)

        # Multiply the vector by the player's speed and delta time so the vector is the length the player should move during the frame
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt

        # add the vector to the player's position to move them during the frame
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_cooldown > 0:
            return
        else:
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
            bullet = Shot(self.position.x, self.position.y, SHOT_RADIUS)
            bullet.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
