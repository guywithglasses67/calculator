import sys
import pygame

orange_buttons = []
dark_gray_buttons = []
light_gray_buttons = []
orange_symbols = ["÷", "×", "−", "+", "="]
light_gray_symbols = ["^", "π", "%"]
dark_gray_symbols = [
    "7", "8", "9",
    "4", "5", "6",
    "1", "2", "3",
    "0", ".", "+/-"
]

pygame.init()

WINDOW_WIDTH = 408
WINDOW_HEIGHT = 720
FPS = 60

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Baba Calc")
clock = pygame.time.Clock()

#font
font = pygame.font.SysFont("Helvetica", 36)

#making buttons
button_size = 70
button_rect = pygame.Rect(100, 100, button_size, button_size)
button_radius = button_size // 2

#orange buttons
def draw_orange_buttons():
    for i in range(5):
        x = WINDOW_WIDTH-95
        y = 330 + (i-1)*90
        button_rect = pygame.Rect(x, y, button_size, button_size)
        orange_buttons.append(button_rect)

#light gray buttons
for i in range(3):
    x = WINDOW_WIDTH - 95 * (int(i)+2)
    y = 240
    button_rect = pygame.Rect(x, y, button_size, button_size)
    light_gray_buttons.append(button_rect)

#dark gray buttons

for row in range(4):
    for column in range(3):
        x = 28 + column * 95
        y = 330 + row * 90

        button_rect = pygame.Rect(x, y, button_size, button_size)
        dark_gray_buttons.append(button_rect)


#drawing buttons
draw_orange_buttons()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))

    for i, button in enumerate(orange_buttons):
        pygame.draw.rect(screen, (255, 127, 0), button, border_radius=button_radius)

        button_text = font.render(orange_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)

        screen.blit(button_text, button_text_rect)

    for i, button in enumerate(dark_gray_buttons):
        pygame.draw.rect(screen, (74, 74, 74), button, border_radius=button_radius)

        button_text = font.render(dark_gray_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)
        
        screen.blit(button_text, button_text_rect)
        
    for i, button in enumerate(light_gray_buttons):
        pygame.draw.rect(screen, (159, 161, 164), button, border_radius=button_radius)

        button_text = font.render(light_gray_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)

        screen.blit(button_text, button_text_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
