import math
from OpenGL.GL import *
from OpenGL.GLU import *

class Towers:
    def __init__(self):
        self.time = 0

    def draw_tower(self, x, z, c1, c2):
        glPushMatrix()
        glTranslatef(x, 0, z)
        
        # andares da torre
        for h in range(6):
            glPushMatrix()
            glTranslatef(0, h * 4, 0)
            self._draw_checkered_block(c1 if h % 2 == 0 else c2, c2 if h % 2 == 0 else c1)
            glPopMatrix()

        glTranslatef(0, 24, 0)
        self._draw_roof(c1)
        
        self._draw_flag(c1)
        glPopMatrix()

    def _draw_checkered_block(self, c1, c2):
        for i in range(4):
            glPushMatrix()
            glRotatef(i * 90, 0, 1, 0)
            glBegin(GL_QUADS)
            # bloco esquerdo
            glColor3fv(c1)
            glVertex3f(-2, 0, 2)
            glVertex3f(0, 0, 2)
            glVertex3f(0, 4, 2)
            glVertex3f(-2, 4, 2)
            # bloco direito
            glColor3fv(c2)
            glVertex3f(0, 0, 2)
            glVertex3f(2, 0, 2)
            glVertex3f(2, 4, 2)
            glVertex3f(0, 4, 2)
            glEnd()
            glPopMatrix()

    def _draw_roof(self, color):
        glColor3fv(color)
        glBegin(GL_TRIANGLES)
        v = [
            [0, 6, 0],   
            [-3, 0, 3],
            [3, 0, 3],
            [3, 0, -3],
            [-3, 0, -3]
        ]
        f = [[0,1,2], [0,2,3], [0,3,4], [0,4,1]]
        for face in f:
            for i in face:
                glVertex3fv(v[i])
        glEnd()
        
    def _draw_flag(self, color):
        self.time += 0.01
        glPushMatrix()
        glTranslatef(0, 6, 0)
        glColor3fv(color)
        glBegin(GL_QUAD_STRIP)
        for i in range(10):
            x = i * 0.5
            y_off = math.sin(self.time * 5 + i * 0.8) * 0.3
            glVertex3f(x, y_off + 1, 0)
            glVertex3f(x, y_off - 1, 0)
        glEnd()
        glPopMatrix()
