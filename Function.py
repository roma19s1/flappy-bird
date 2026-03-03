from Data import *

class Bird(pygame.Rect):
    def __init__(self, x, y, width, height, image_list, gravity=1):
        super().__init__(x, y, width, height)
        self.image_list = image_list
        self.image_index = 0
        self.image = self.image_list[self.image_index]
        self.velocity = 0
        self.gravity = gravity
        self.jump_strength = -18

    def move(self):
        self.velocity += self.gravity
        self.y += self.velocity
        self.image_index = (self.image_index + 1) % (len(self.image_list) * 5)
        self.image = self.image_list[self.image_index // 5]

    def jump(self):
        self.velocity = self.jump_strength

    def draw(self, window):
        window.blit(self.image, (self.x, self.y))


class Pipe(pygame.Rect):
    def __init__(self, x, y, flipped=False):
        super().__init__(x, y, pipe_size[0], pipe_size[1])
        self.flipped = flipped
        self.scored = False

    def move(self, speed):
        self.x -= speed

    def draw(self, window):
        if self.flipped:
            flipped_image = pygame.transform.flip(image_pipe, False, True)
            window.blit(flipped_image, (self.x, self.y))
        else:
            window.blit(image_pipe, (self.x, self.y))


class Background:
    def __init__(self, image, size, speed):
        self.image = image
        self.size = size
        self.speed = speed
        self.x1 = 0
        self.x2 = size[0]

    def move(self):
        self.x1 -= self.speed
        self.x2 -= self.speed
        if self.x1 <= -self.size[0]:
            self.x1 = self.size[0]
        if self.x2 <= -self.size[0]:
            self.x2 = self.size[0]

    def draw(self, window):
        window.blit(self.image, (self.x1, 0))
        window.blit(self.image, (self.x2, 0))
