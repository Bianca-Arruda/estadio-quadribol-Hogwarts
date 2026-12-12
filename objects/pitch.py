import math
from OpenGL.GL import *
from OpenGL.GLU import *

class QuidditchPitch:
    def __init__(self):
        self.pitch_y = 0.5

    def draw(self):
        # campo 
        glColor3f(0.13, 0.55, 0.13)  
        glBegin(GL_POLYGON)
        for i in range(360):
            rad = math.radians(i)
            x = math.cos(rad) * 60
            z = math.sin(rad) * 40
            glVertex3f(x, self.pitch_y, z)
        glEnd()

        # areia
        glColor3f(0.76, 0.70, 0.50)
        for side in [-50, 50]:
            glPushMatrix()
            glTranslatef(side, self.pitch_y + 0.01, 0)
            glBegin(GL_POLYGON)
            for i in range(360):
                rad = math.radians(i)
                glVertex3f(
                    math.cos(rad) * 10,
                    0,
                    math.sin(rad) * 10
                )
            glEnd()
            glPopMatrix()

        # marcações do campo
        glLineWidth(3)
        glColor3f(1, 1, 1)
        self._draw_circle(59.5, 39.5)
        self._draw_circle(10, 10)

        glBegin(GL_LINES)
        glVertex3f(0, self.pitch_y + 0.05, -40)
        glVertex3f(0, self.pitch_y + 0.05, 40)
        glEnd()

    def _draw_circle(self, rx, rz):
        glBegin(GL_LINE_LOOP)
        for i in range(100):
            rad = math.radians(i * 3.6)
            glVertex3f(
                math.cos(rad) * rx,
                self.pitch_y + 0.05,
                math.sin(rad) * rz
            )
        glEnd()
