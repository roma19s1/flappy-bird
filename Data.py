import pygame
import os

pygame.init()

window_size = (1920, 1080)
bird_size = (50, 30)
pipe_size = (100, 600)
background_size = (1920, 1080)

window = pygame.display.set_mode(window_size)
pygame.display.set_caption("Flappy Bird")

FPS = 165

Blue = (0, 191, 255)
Green = (0, 255, 0)

abs_path = os.path.abspath(__file__ + "/..")
image_path = os.path.join(abs_path, "image")

image_bird = [
    pygame.transform.scale(pygame.image.load(os.path.join(image_path, "Bird_1.png")), bird_size).convert_alpha(),
    pygame.transform.scale(pygame.image.load(os.path.join(image_path, "Bird_2.png")), bird_size).convert_alpha()
]

image_pipe = pygame.transform.scale(
    pygame.image.load(os.path.join(image_path, "Tube.png")).convert_alpha(), pipe_size)

image_background = pygame.transform.scale(
    pygame.image.load(os.path.join(image_path, "Background.png")).convert_alpha(), background_size)
