import pygame

#initialize
pygame.init()

#set screen
screen = pygame.display.set_mode((400, 400))

#set image icon and change app caption
icon = pygame.image.load(r"C:\Users\graha\Documents\workspace\Mini Project\chud_icon.png")

pygame.display.set_icon(icon)

running = True

pygame.display.set_caption('chud')

#start up game, and exit fn
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #screen color change
    screen.fill((24, 155, 204))

    # Choosing red color for the rectangle
    color = (255,255,0)

    # Drawing Rectangle
    pygame.draw.rect(screen, color, pygame.Rect(30, 30, 60, 60))

    # The pygame.display.flip() method is used 
    # to update content on the display screen
    pygame.display.flip()



pygame.quit()