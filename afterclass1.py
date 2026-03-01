import pygame

pygame.init()
white= (58,58,58)
clock= pygame.time.Clock()

screen = pygame.display.set_mode((500,500))
pygame.display.set_caption("My first game screen")
image= pygame.image.load("")
size= (300,300)
image= pygame.transform.scale(image,size)
position= (0,0)

while True:
    screen.fill(white)
    screen.bilit(image,position)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit
            quit()

    pygame.display.flip