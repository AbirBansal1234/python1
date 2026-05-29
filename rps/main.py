import pygame
import random
import sys
pygame.init()
WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissors")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
font = pygame.font.SysFont(None, 40)
rock_img = pygame.image.load("C:\\Users\\bansa\\rock.png")
paper_img = pygame.image.load("C:\\Users\\bansa\\paper.png")
scissors_img = pygame.image.load("C:\\Users\\bansa\\scissors.png")

rock_img=pygame.transform.scale(rock_img, (150, 150))
paper_img=pygame.transform.scale(paper_img, (150, 150))
scissors_img=pygame.transform.scale(scissors_img, (150, 150))
image_dict = {"rock": rock_img, "paper": paper_img, "scissors": scissors_img}
choices = ["rock", "paper", "scissors"]
player_choice = " "
computer_choice = " "
result_text = " "
score_player = 0
score_computer = 0

class Button:
    def __init__(self, x, y, img, name):
      
        self.img = img
        self.rect = self.img.get_rect(topleft=(x, y))
        self.name = name

    def draw(self):
        screen.blit(self.img, self.rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)
btn_rock = Button(50, 330, rock_img, "Rock")
btn_paper = Button(275, 330, paper_img, "Paper")
btn_scissors = Button(500, 330, scissors_img, "Scissors")

def determine_winner(p,c):
    if p == c:
        return "It's a tie!"
    elif (p == "Rock" and c == "Scissors") or (p == "Paper" and c == "Rock") or (p == "Scissors" and c == "Paper"):
        return "Player wins!"
    else:
        return "Computer wins!"
    
running = True
while running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            for btn in [btn_rock, btn_paper, btn_scissors]:
                if btn.is_clicked(pos):
                    player_choice = btn.name
                    computer_choice = random.choice(choices)
                    result_text = determine_winner(player_choice, computer_choice)
                    if result_text == "Player wins!":
                        score_player += 1
                    elif result_text == "Computer wins!":
                        score_computer += 1
    title = font.render("Rock Paper Scissors", True, BLACK)
    screen.blit(title, (200, 20))
    score_text = font.render(f"Player: {score_player}  Computer: {score_computer}", True, BLACK)
    screen.blit(score_text, (180, 70))

    if player_choice :
        screen.blit(image_dict[player_choice], (100, 130))
        
    if computer_choice:
        screen.blit(image_dict[computer_choice], (450, 130))
    result_render = font.render(result_text, True, BLACK)
    screen.blit(result_render, (250, 300))
    
    btn_rock.draw()
    btn_paper.draw()
    btn_scissors.draw()

    pygame.display.update()
pygame.quit()
sys.exit()