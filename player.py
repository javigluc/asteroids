import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS, PLAYER_SHOOT_SPEED

class Player(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.shoot_cooldown_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.shoot_cooldown_timer <= 0:
                self.shoot()
                self.shoot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS


    def move(self, dt):
        vec = pygame.Vector2(0,1)
        rotated_vector = vec.rotate(self.rotation)
        rotated_vector_with_speed = rotated_vector * (PLAYER_SPEED * dt)
        self.position += rotated_vector_with_speed

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, radius=SHOT_RADIUS)
        shot_vel = pygame.Vector2(0,1)
        shot_vel_rotated = shot_vel.rotate(self.rotation)
        fast_shot_vel_rotated = shot_vel_rotated * PLAYER_SHOOT_SPEED
        shot.velocity = fast_shot_vel_rotated
        

