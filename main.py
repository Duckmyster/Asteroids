import pygame

from constants import *
from player import Player

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #FPS
    clock = pygame.time.Clock()
    dt = 0

    #create player
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    running = True
    while running == True:

        #renders background
        screen.fill("black")

        player.update(dt)

        #renders Player
        player.draw(screen)

        pygame.display.flip()



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
    
        #limit frames to 60fps
        dt = (clock.tick(60) / 1000)

if __name__ == "__main__":
    main()