from OpenGL.GL import *
from OpenGL.GLU import *
import random
import math

class Environment:
    def __init__(self):
        self.trees = []
        self.arch_radius = 70   
        self.scene_radius = 300 
        self.safe_margin = 20   
        self.num_trees = 100    
        self.ground_y = -0.5  
        self._generate_trees()

    def _generate_trees(self):
        for _ in range(self.num_trees):
            while True:
                angle = random.uniform(0, 2*math.pi)
                radius = random.uniform(self.arch_radius + self.safe_margin, self.scene_radius - 20)
                x = math.cos(angle) * radius
                z = math.sin(angle) * radius

                if math.sqrt(x**2 + z**2) > self.arch_radius + self.safe_margin:
                    break

            type_tree = random.choice(["pine", "oak"])
            height = random.uniform(8, 25)
            green_tone = random.uniform(0.6, 0.9)
            self.trees.append({
                "x": x,
                "z": z,
                "height": height,
                "type": type_tree,
                "green": green_tone
            })

    def _draw_ground(self):
        glColor3f(0.05, 0.35, 0.05)
        glBegin(GL_QUADS)
        glVertex3f(-self.scene_radius, self.ground_y, -self.scene_radius)
        glVertex3f(self.scene_radius, self.ground_y, -self.scene_radius)
        glVertex3f(self.scene_radius, self.ground_y, self.scene_radius)
        glVertex3f(-self.scene_radius, self.ground_y, self.scene_radius)
        glEnd()

    def _draw_trunk(self, height, radius=0.5):
        glPushMatrix()
        glColor3f(0.45, 0.25, 0.1)
        quad = gluNewQuadric()

        glRotatef(-90, 1, 0, 0)
        gluCylinder(quad, radius, radius, height, 12, 3)
        gluDeleteQuadric(quad)
        glPopMatrix()

    def _draw_crown(self, height, type_tree="pine", green_tone=0.7):
        glPushMatrix()
        if type_tree == "pine":
            glColor3f(0.0, green_tone, 0.0)
            layers = max(2, int(height // 2))
            for i in range(layers):
                y = i * 2 + 0.5
                size = (layers - i) * 1.5
                glBegin(GL_TRIANGLES)
                # frente
                glVertex3f(0, y + 1, 0)
                glVertex3f(-size/2, y, size/2)
                glVertex3f(size/2, y, size/2)
                # lado direito
                glVertex3f(0, y + 1, 0)
                glVertex3f(size/2, y, size/2)
                glVertex3f(size/2, y, -size/2)
                # trás
                glVertex3f(0, y + 1, 0)
                glVertex3f(size/2, y, -size/2)
                glVertex3f(-size/2, y, -size/2)
                # lado esquerdo
                glVertex3f(0, y + 1, 0)
                glVertex3f(-size/2, y, -size/2)
                glVertex3f(-size/2, y, size/2)
                glEnd()
        elif type_tree == "oak":
            glColor3f(0.0, green_tone, 0.0)
            quad = gluNewQuadric()
            gluSphere(quad, height / 2, 12, 12)
            gluDeleteQuadric(quad)
        glPopMatrix()

    def draw_hills(self):
        self._draw_ground()

        glColor3f(0.07, 0.4, 0.07)
        num_rings = 6
        ring_step = (self.scene_radius - self.arch_radius - self.safe_margin) / num_rings

        for r in range(num_rings):
            radius_inner = self.arch_radius + self.safe_margin + r * ring_step
            radius_outer = self.arch_radius + self.safe_margin + (r + 1) * ring_step
            height_inner = self.ground_y + 0.5 + r * 0.5
            height_outer = self.ground_y + 0.5 + (r + 1) * 0.5
            segments = 72

            glColor3f(0.07 + 0.01*r, 0.4 + 0.01*r, 0.07 + 0.01*r)
            for i in range(segments):
                angle1 = 2 * math.pi * i / segments
                angle2 = 2 * math.pi * (i + 1) / segments

                x1_inner = math.cos(angle1) * radius_inner
                z1_inner = math.sin(angle1) * radius_inner
                x2_inner = math.cos(angle2) * radius_inner
                z2_inner = math.sin(angle2) * radius_inner

                x1_outer = math.cos(angle1) * radius_outer
                z1_outer = math.sin(angle1) * radius_outer
                x2_outer = math.cos(angle2) * radius_outer
                z2_outer = math.sin(angle2) * radius_outer

                glBegin(GL_QUADS)
                glVertex3f(x1_inner, height_inner, z1_inner)
                glVertex3f(x2_inner, height_inner, z2_inner)
                glVertex3f(x2_outer, height_outer, z2_outer)
                glVertex3f(x1_outer, height_outer, z1_outer)
                glEnd()

        for tree in self.trees:
            glPushMatrix()
            base_y = self.ground_y + 0.2
            glTranslatef(tree["x"], base_y, tree["z"])
            self._draw_trunk(tree["height"] * 0.3, radius=0.5)
            glTranslatef(0, tree["height"] * 0.3 + 0.2, 0)
            self._draw_crown(tree["height"], tree["type"], tree["green"])
            glPopMatrix()
