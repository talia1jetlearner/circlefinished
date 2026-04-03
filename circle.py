import pygame
pygame.init()

WIDTH= 600
HEIGHT= 600

screen= pygame.display.set_mode((WIDTH,HEIGHT))

screen.fill("white")

class Circle:
    def __init__(self,radius,color,pos,width):
        self.surface= screen
        self.radius= radius
        self.color= color
        self.pos= pos
        self.width= width
        

    def draw(self):
        self.circle_draw= pygame.draw.circle(self.surface,self.color,self.pos,self.radius,self.width)

    def grow(self,r):
        self.radius+=r
        self.circle_draw= pygame.draw.circle(self.surface,self.color,self.pos,self.radius,self.width)

circle= Circle(50,"blue",(300,300),0)

while True:
    
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        pygame.display.update()

    for event in pygame.event.get():
        if event.type== pygame.MOUSEBUTTONDOWN:
            screen.fill("white")
            circle.draw()
            pygame.display.update()
        elif event.type== pygame.MOUSEBUTTONUP:
            screen.fill("white")
            circle.grow(20)
            pygame.display.update()
    




    