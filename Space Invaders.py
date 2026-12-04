import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

class player():
    def __init__(self, x, y, width):
        self.x=x
        self.y=y
        self.width=width

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), (self.x, self.y, self.width, self.width))


p1 = player (10, 660, 40)    

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: #putting the space input as a KEYDOWN event instead of a get_pressed allows it to execute only once per press
            pass

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")
    
    p1.draw(screen)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and p1.x > 30:
            p1.x -= 10
    if keys[pygame.K_d] and p1.x + p1.width < 1250:
            p1.x += 10


    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
