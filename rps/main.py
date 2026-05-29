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
rock_img = pygame.image.load("rock.png")
paper_img = pygame.image.load("paper.png")
scissors_img = pygame.image.load("scissors.png")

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