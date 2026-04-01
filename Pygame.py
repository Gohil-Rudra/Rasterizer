import pygame
import numpy as np
class Screen:
    def __init__(self,Cw,Ch):
        self.Cw = Cw
        self.Ch = Ch
        pygame.init()
        self.screen = pygame.display.set_mode((Cw,Ch))
        self.screen.fill((0,0,0))

    def PutPixel(self,Cx,Cy,Color,scale = 2):
        Sx = self.Cw//2 + Cx * scale # screen X = offset + logical_x * scale
        Sy = self.Ch//2 - Cy * scale # screen Y
        Color = np.clip(Color,0,255)
        for dx in range(scale):
            for dy in range(scale):
                self.screen.set_at((int(Sx+dx),int(Sy+dy)),Color)

    def Display(self):
        pygame.display.flip()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        pygame.quit()

if __name__ == "__main__":
    canvas = Screen(500,500)
    for i in range(100):
        for j in range(100):
            canvas.PutPixel(i,j,(255,0,0))
    canvas.Display()
