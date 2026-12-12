import math
import pygame
from OpenGL.GLU import *

class Camera:
    def __init__(self):
        self.distance = 70.0
        self.min_distance = 20
        self.max_distance = 200

        self.yaw = 0.0    
        self.pitch = 30.0 
        self.pitch_min = -85
        self.pitch_max = 85

        self.target = [0.0, 0.0, 0.0]

        self.move_speed = 1.5
        self.rotate_speed = 1.5
        self.zoom_speed = 5.0

    def handle_keyboard(self, keys):
        if keys[pygame.K_UP]:
            self.target[1] += self.move_speed
        if keys[pygame.K_DOWN]:
            self.target[1] -= self.move_speed

        rad = math.radians(self.yaw)
        if keys[pygame.K_LEFT]:
            self.target[0] -= math.cos(rad) * self.move_speed
            self.target[2] += math.sin(rad) * self.move_speed
        if keys[pygame.K_RIGHT]:
            self.target[0] += math.cos(rad) * self.move_speed
            self.target[2] -= math.sin(rad) * self.move_speed

        if keys[ord('w')]:
            self.distance -= self.move_speed
        if keys[ord('s')]:
            self.distance += self.move_speed
        self.distance = max(self.min_distance, min(self.max_distance, self.distance))

        if keys[ord('a')]:
            self.yaw -= self.rotate_speed
        if keys[ord('d')]:
            self.yaw += self.rotate_speed
        if keys[ord('q')]:
            self.pitch += self.rotate_speed
        if keys[ord('e')]:
            self.pitch -= self.rotate_speed
        self.pitch = max(self.pitch_min, min(self.pitch_max, self.pitch))

    def zoom(self, delta):
        self.distance -= delta * self.zoom_speed
        self.distance = max(self.min_distance, min(self.max_distance, self.distance))

    def apply(self):
        p_rad = math.radians(self.pitch)
        y_rad = math.radians(self.yaw)

        cx = self.target[0] + self.distance * math.cos(p_rad) * math.sin(y_rad)
        cy = self.target[1] + self.distance * math.sin(p_rad)
        cz = self.target[2] + self.distance * math.cos(p_rad) * math.cos(y_rad)

        gluLookAt(
            cx, cy, cz,
            self.target[0], self.target[1], self.target[2],
            0, 1, 0
        )
