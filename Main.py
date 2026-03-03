from Function import *
import pygame
from random import randint

clock = pygame.time.Clock()

bird = Bird(300, window_size[1] // 2 - bird_size[1] // 2, bird_size[0], bird_size[1], image_bird)
background = Background(image_background, background_size, 3)

pipes = []
pipe_timer = 0
pipe_gap = 300
pipe_speed = 6

score = 0
font = pygame.font.SysFont("Arial", 60)

game = True
while game:
    clock.tick(FPS)
    events = pygame.event.get()
    window.fill((0, 0, 0))

    background.move()
    background.draw(window)

    bird.move()
    bird.draw(window)

    pipe_timer += 1
    if pipe_timer >= 90:
        pipe_timer = 0
        pipe_height = randint(200, 700)
        pipes.append(Pipe(window_size[0], pipe_height - pipe_size[1], flipped=True))
        pipes.append(Pipe(window_size[0], pipe_height + pipe_gap))

    for pipe in pipes[:]:
        pipe.move(pipe_speed)
        pipe.draw(window)
  
        if pipe.right < 0:
            pipes.remove(pipe)
            continue

        if (not pipe.flipped) and (not pipe.scored) and (pipe.right < bird.left):
            score += 1
            pipe.scored = True

        if bird.colliderect(pipe):
            game = False

    if bird.top < 0 or bird.bottom > window_size[1]:
        game = False

    for event in events:
        if event.type == pygame.QUIT:
            game = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.jump()

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    window.blit(score_text, (50, 50))

    clock.tick(FPS)
    pygame.display.flip()
