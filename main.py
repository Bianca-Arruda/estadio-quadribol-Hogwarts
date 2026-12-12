import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

from camera import Camera
from objects.pitch import QuidditchPitch
from objects.entities import Snitch, Seeker
from objects.towers import Towers
from objects.goal_posts import GoalPosts
from objects.stands import Stands
from objects.environment import Environment


def main():
    pygame.init()
    display = (1280, 720)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Estádio de Quadribol de Hogwarts - CG P2")

    glEnable(GL_DEPTH_TEST)
    glEnable(GL_TEXTURE_2D)

    # céu
    glClearColor(0.5, 0.7, 1.0, 1.0)

    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, (display[0]/display[1]), 0.5, 1000.0)
    glMatrixMode(GL_MODELVIEW)

    pitch = QuidditchPitch()
    snitch = Snitch()
    seeker = Seeker(snitch)
    camera = Camera()
    towers = Towers()
    goals = GoalPosts()
    stands = Stands(slices=124, field_radius=50)
    env = Environment()

    clock = pygame.time.Clock()

    while True:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                return
            if event.type == MOUSEWHEEL:
                camera.zoom(event.y)

        keys = pygame.key.get_pressed()
        camera.handle_keyboard(keys)

        snitch.update(dt)
        seeker.update(dt)

        # renderização
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        camera.apply()

        # cenário
        pitch.draw()
        snitch.draw()
        seeker.draw()
        env.draw_hills()  
        stands.draw()

        tower_radius = stands.radius * 0.8
        tower_positions = [
            ( tower_radius, 0,  tower_radius),
            (-tower_radius, 0,  tower_radius),
            ( tower_radius, 0, -tower_radius),
            (-tower_radius, 0, -tower_radius)
        ]
        tower_colors = [
            ((0, 0.3, 0), (0.7, 0.7, 0.7)),
            ((0.6, 0, 0), (1, 0.8, 0)),
            ((0.1, 0.2, 0.7), (0.75, 0.75, 0.75)),
            ((0.85, 0.75, 0.1), (0.1, 0.1, 0.1))
        ]
        for pos, colors in zip(tower_positions, tower_colors):
            towers.draw_tower(pos[0], pos[2], colors[0], colors[1])

        goals.draw(55)
        goals.draw(-55)

        pygame.display.flip()

if __name__ == "__main__":
    main()
