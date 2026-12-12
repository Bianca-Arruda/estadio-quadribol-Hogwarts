from OpenGL.GL import *
from OpenGL.GLU import *
import math

class GoalPosts:
    def __init__(self):
        self.angle = 0  
        self.aro_offset = 2.1  

    def draw(self, x_pos):
        self.angle += 1

        for z_off, h in [(-5, 15), (0, 20), (5, 15)]:
            glPushMatrix()
            glTranslatef(x_pos, 0, z_off)

            # mastro
            glColor3f(0.7, 0.7, 0.7)
            quad = gluNewQuadric()
            glPushMatrix()
            glRotatef(-90, 1, 0, 0) 
            gluCylinder(quad, 0.3, 0.3, h, 12, 1)
            glPopMatrix()

            glPushMatrix()

            glTranslatef(0, h + self.aro_offset, 0)
            glRotatef(self.angle, 0, 1, 0) 
            glColor3f(1.0, 0.8, 0.0)

            self._draw_torus(2.0, 0.2)
            glPopMatrix()

            glPopMatrix()

    def _draw_torus(self, r_major, r_minor, slices=20, stacks=20):
        for i in range(slices):
            lat0 = math.pi * (-0.5 + float(i) / slices)
            lat1 = math.pi * (-0.5 + float(i + 1) / slices)
            glBegin(GL_QUAD_STRIP)
            for j in range(stacks + 1):
                lng = 2 * math.pi * float(j) / stacks
                for lat in [lat0, lat1]:
                    x = math.cos(lng) * (r_major + r_minor * math.cos(lat))
                    y = math.sin(lng) * (r_major + r_minor * math.cos(lat))
                    z = r_minor * math.sin(lat)
                    glVertex3f(x, y, z)
            glEnd()
