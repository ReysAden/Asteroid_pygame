from constants import LINE_WIDTH, SHOT_RADIUS
from circleshape import CircleShape
import pygame
class Shot(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)


    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)


    def update(self, dt: float) -> None:

        # must override
        self.position += self.velocity * dt
