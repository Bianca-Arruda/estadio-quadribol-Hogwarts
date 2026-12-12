
import math
from OpenGL.GL import *
from OpenGL.GLU import *


class Snitch:
    def __init__(self):
        self.pos = [0, 20, 0]
        self.time = 0
        self.quad = gluNewQuadric()

    def update(self, dt):
        self.time += dt

        self.pos[0] = (
            math.sin(self.time * 2.1) * 30
            + math.cos(self.time * 0.5) * 10
        )
        self.pos[1] = 15 + math.sin(self.time * 1.5) * 8
        self.pos[2] = math.cos(self.time * 1.8) * 20

    def draw(self):
        glPushMatrix()
        glTranslatef(*self.pos)

        # a esfera dourada
        glColor3f(1.0, 0.78, 0.08)
        gluSphere(self.quad, 0.4, 32, 32)

        # aura dourada
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE)
        glDepthMask(GL_FALSE)

        glColor4f(1.0, 0.75, 0.1, 0.22)
        gluSphere(self.quad, 0.68, 24, 24)

        glDepthMask(GL_TRUE)
        glDisable(GL_BLEND)

        # as asas batendo
        wing_angle = math.sin(self.time * 90) * 55

        for side in (-1, 1):
            glPushMatrix()

            # articulação de cada asa
            glTranslatef(side * 0.3, 0.05, 0)
            glRotatef(side * wing_angle, 0, 0, 1)

            # silhueta da asa
            glColor4f(0.92, 0.95, 1.0, 0.9)

            glBegin(GL_TRIANGLE_FAN)
            glVertex3f(0, 0, 0)
            glVertex3f(side * 0.65, 0.28, 0)
            glVertex3f(side * 1.4, 0.55, 0)
            glVertex3f(side * 2.3, 0.4, 0)
            glVertex3f(side * 2.8, 0.08, 0)
            glVertex3f(side * 2.2, -0.12, 0)
            glVertex3f(side * 1.3, -0.2, 0)
            glVertex3f(side * 0.5, -0.1, 0)
            glVertex3f(0, 0, 0)
            glEnd()

            # detalhes das penas
            glColor4f(1.0, 1.0, 1.0, 0.95)

            for i in range(5):
                x = side * (0.45 + i * 0.43)
                y = 0.18 - i * 0.035

                glBegin(GL_TRIANGLES)
                glVertex3f(side * 0.12, 0, 0.02)
                glVertex3f(x, y + 0.18, 0.02)
                glVertex3f(
                    x + side * 0.48,
                    y - 0.12,
                    0.02
                )
                glEnd()

            glPopMatrix()

        glPopMatrix()


class Seeker:
    def __init__(self, snitch):
        self.pos = [0, 15, 30]
        self.snitch = snitch
        self.ts = 0
        self.tilt = 0
        self.quad = gluNewQuadric()

    def update(self, dt):
        # movimento em direção ao Pomo
        for i in range(3):
            self.pos[i] += (
                (self.snitch.pos[i] - self.pos[i])
                * min(dt * 1.5, 1.0)
            )

        self.tilt = max(
            -35,
            min(35, (self.snitch.pos[0] - self.pos[0]) * 1.5)
        )

    def draw(self):
        glPushMatrix()
        glTranslatef(*self.pos)

        glRotatef(self.tilt, 0, 0, 1)
        glRotatef(-10, 1, 0, 0)

        # Corpo da túnica de grifinória
        glColor3f(0.48, 0.025, 0.06)

        glPushMatrix()
        glTranslatef(0, 0.0, 0)
        glScalef(0.52, 1.05, 0.36)
        self._draw_cube()
        glPopMatrix()

        # faixa dourada na frente
        glColor3f(1.0, 0.72, 0.08)

        glPushMatrix()
        glTranslatef(0, 0.0, 0.37)
        glScalef(0.09, 0.9, 0.025)
        self._draw_cube()
        glPopMatrix()

        # gola da túnica
        glColor3f(0.95, 0.75, 0.2)

        glPushMatrix()
        glTranslatef(0, 0.92, 0.02)
        glScalef(0.24, 0.12, 0.38)
        self._draw_cube()
        glPopMatrix()

        glColor3f(0.94, 0.72, 0.54)

        glPushMatrix()
        glTranslatef(0, 1.38, 0)
        gluSphere(self.quad, 0.32, 24, 24)
        glPopMatrix()

        # cabelo preto do bruxo
        glColor3f(0.025, 0.02, 0.025)

        glPushMatrix()
        glTranslatef(0, 1.55, -0.04)
        glScalef(1.0, 0.58, 1.0)
        gluSphere(self.quad, 0.33, 24, 18)
        glPopMatrix()

        # franjinha
        glPushMatrix()
        glTranslatef(0, 1.48, 0.24)
        glScalef(0.55, 0.25, 0.3)
        gluSphere(self.quad, 0.25, 16, 12)
        glPopMatrix()

        # os olhos
        glColor3f(0.04, 0.03, 0.025)

        for side in (-1, 1):
            glPushMatrix()
            glTranslatef(side * 0.12, 1.40, 0.285)
            glScalef(0.04, 0.045, 0.025)
            gluSphere(self.quad, 1.0, 12, 12)
            glPopMatrix()

        # óculos redondos
        glColor3f(0.025, 0.025, 0.025)
        glLineWidth(2.0)

        for side in (-1, 1):
            glPushMatrix()
            glTranslatef(side * 0.12, 1.40, 0.305)

            glBegin(GL_LINE_LOOP)
            for i in range(32):
                angle = 2 * math.pi * i / 32
                glVertex3f(
                    0.105 * math.cos(angle),
                    0.105 * math.sin(angle),
                    0
                )
            glEnd()

            glPopMatrix()

        # ponte dos óculos
        glBegin(GL_LINES)
        glVertex3f(-0.015, 1.40, 0.31)
        glVertex3f(0.015, 1.40, 0.31)
        glEnd()

        #braços do bruxo
        glColor3f(0.48, 0.025, 0.06)

        for side in (-1, 1):
            glPushMatrix()

            glTranslatef(side * 0.48, 0.48, 0)
            glRotatef(side * 55, 0, 0, 1)
            glRotatef(90, 1, 0, 0)

            gluCylinder(
                self.quad,
                0.12, 0.085, 0.65, 12, 2
            )

            glPopMatrix()

        # mãos do bruxo
        glColor3f(0.94, 0.72, 0.54)

        for side in (-1, 1):
            glPushMatrix()
            glTranslatef(side * 0.72, 0.30, -0.05)
            gluSphere(self.quad, 0.11, 12, 12)
            glPopMatrix()

        # pernas do bruxo
        glColor3f(0.12, 0.10, 0.12)

        for side in (-1, 1):
            glPushMatrix()

            glTranslatef(side * 0.22, -0.85, 0)
            glRotatef(90, 1, 0, 0)

            gluCylinder(
                self.quad,
                0.13, 0.09, 0.8, 12, 2
            )

            glPopMatrix()

            # botas
            glColor3f(0.12, 0.055, 0.025)

            glPushMatrix()
            glTranslatef(side * 0.22, -1.65, 0.12)
            glScalef(0.15, 0.12, 0.25)
            self._draw_cube()
            glPopMatrix()

            glColor3f(0.12, 0.10, 0.12)

        #vassoura
        self._draw_broom()

        glPopMatrix()

    def _draw_broom(self):
        # haste de madeira
        glColor3f(0.32, 0.16, 0.055)

        glPushMatrix()
        glTranslatef(0, -0.65, -2.5)
        glRotatef(-5, 1, 0, 0)

        gluCylinder(
            self.quad, 0.065, 0.045, 5.5, 16, 2
        )

        glPopMatrix()

        # cerdas da vassoura
        glColor3f(0.62, 0.42, 0.16)

        glPushMatrix()
        glTranslatef(0, -0.65, 2.9)

        for i in range(12):
            glPushMatrix()

            glRotatef(i * 30, 0, 0, 1)
            glRotatef(20, 1, 0, 0)

            gluCylinder(
                self.quad, 0.045, 0.008, 1.1, 8, 1
            )

            glPopMatrix()

        glPopMatrix()

    #funçao que desenha um cubo 3D para formar partes do corpo do bruxo.
    def _draw_cube(self):
        glBegin(GL_QUADS)

        #frente
        glVertex3f(-1, -1, 1)
        glVertex3f(1, -1, 1)
        glVertex3f(1, 1, 1)
        glVertex3f(-1, 1, 1)

        # trás
        glVertex3f(-1, -1, -1)
        glVertex3f(-1, 1, -1)
        glVertex3f(1, 1, -1)
        glVertex3f(1, -1, -1)

        # esquerda
        glVertex3f(-1, -1, -1)
        glVertex3f(-1, -1, 1)
        glVertex3f(-1, 1, 1)
        glVertex3f(-1, 1, -1)

        # direita
        glVertex3f(1, -1, -1)
        glVertex3f(1, 1, -1)
        glVertex3f(1, 1, 1)
        glVertex3f(1, -1, 1)

        # cima
        glVertex3f(-1, 1, -1)
        glVertex3f(-1, 1, 1)
        glVertex3f(1, 1, 1)
        glVertex3f(1, 1, -1)

        # baixo
        glVertex3f(-1, -1, -1)
        glVertex3f(1, -1, -1)
        glVertex3f(1, -1, 1)
        glVertex3f(-1, -1, 1)

        glEnd()
