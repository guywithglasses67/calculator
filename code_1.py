import sys
import pygame

orange_buttons = []
dark_gray_buttons = []
light_gray_buttons = []
orange_symbols = ["÷", "×", "−", "+", "="]
light_gray_symbols = ["^", "π", "AC"]
dark_gray_symbols = [
    "7", "8", "9",
    "4", "5", "6",
    "1", "2", "3",
    "0", ".", "+/-"
]
equation = ""
calculate = False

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

        if event.type  == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()

            if not calculate:
                #orange buttons
                for i, button in enumerate(orange_buttons):
                    if button.collidepoint(mouse_pos):
                        if orange_symbols[i] == "=":
                            calculate = True

                            equation = equation.replace("^", "**")
                            equation = equation.replace("×", "*")
                            equation = equation.replace("÷", "/")
                            equation = equation.replace("−", "-")
                            equation = equation.replace("π", "3.141592")
                            equation = equation.replace("+/-", "(-1)")

                            answer = str(eval(equation))

                        else:
                            equation = equation + orange_symbols[i]
                        
                #light gray buttons
                for i, button in enumerate(light_gray_buttons):
                    if button.collidepoint(mouse_pos):

                        if light_gray_symbols[i] == "AC":
                            calculate = False
                            equation = ""
                        else:
                            equation = equation + str(light_gray_symbols[i])

                #dark gray buttons
                for i, button in enumerate(dark_gray_buttons):
                    if button.collidepoint(mouse_pos):
                        equation = equation + str(dark_gray_symbols[i])
                
    screen.fill((30, 30, 30))

    mouse_pos = pygame.mouse.get_pos()

    for i, button in enumerate(orange_buttons):
        if button.collidepoint(mouse_pos):
            color = (255, 170, 0)
        else:
            color = (255, 127, 0)

        pygame.draw.rect(screen, color, button, border_radius=button_radius)

        button_text = font.render(orange_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)

        screen.blit(button_text, button_text_rect)

    for i, button in enumerate(dark_gray_buttons):
        if button.collidepoint(mouse_pos):
            color = (100, 100, 100)
        else:
            color = (74, 74, 74)

        pygame.draw.rect(screen, color, button, border_radius=button_radius)

        button_text = font.render(dark_gray_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)
        
        screen.blit(button_text, button_text_rect)
        
    for i, button in enumerate(light_gray_buttons):
        if button.collidepoint(mouse_pos):
            color = (128, 128, 128)
        else:
            color = (159, 161, 164)

        pygame.draw.rect(screen, color, button, border_radius=button_radius)

        button_text = font.render(light_gray_symbols[i], True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center = button.center)

        screen.blit(button_text, button_text_rect)

        #draw the equation on the screen
        if calculate:
            answer_text = font.render(answer, True, (255, 255, 255))
            answer_text_rect = answer_text.get_rect(midright = (WINDOW_WIDTH-50, 200))
            screen.blit(answer_text, answer_text_rect)

        if not calculate:
            equation_text = font.render(equation, True, (255, 255, 255))
            equation_text_rect = equation_text.get_rect(midright = (WINDOW_WIDTH-50, 200))
            screen.blit(equation_text, equation_text_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()