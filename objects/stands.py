import math
from OpenGL.GL import *
from OpenGL.GLU import *

GREEN  = (0, 0.3, 0)
RED    = (0.6, 0, 0)
YELLOW = (0.85, 0.75, 0.1)
BLUE   = (0.1, 0.2, 0.7)
LIGHT_GRAY1 = (0.7, 0.7, 0.7)
YELLOW_ORANGE = (1, 0.8, 0)
LIGHT_GRAY2 = (0.75, 0.75, 0.75)
DARK_GRAY = (0.1, 0.1, 0.1)

COLOR_SEQUENCES = [
    [GREEN, LIGHT_GRAY1],  
    [RED, YELLOW_ORANGE],   
    [YELLOW, DARK_GRAY], 
    [BLUE, LIGHT_GRAY2]  
]

class Stands:
    def __init__(self, slices=128, field_radius=20):
        self.slices = slices
        self.field_radius = field_radius
        self.radius = field_radius + 12
        self.levels = 4  
        self.height_per_level = 3

    def draw(self):
        slices_per_section = self.slices // len(COLOR_SEQUENCES)
        
        for section_idx, colors in enumerate(COLOR_SEQUENCES):
            start_slice = section_idx * slices_per_section
            end_slice = start_slice + slices_per_section

            for level in range(self.levels):
                y = level * self.height_per_level
                for i in range(start_slice, end_slice):
                    angle1 = 2 * math.pi * i / self.slices
                    angle2 = 2 * math.pi * (i + 1) / self.slices
                    color = colors[(i + level) % len(colors)]
                    self._draw_slice(angle1, angle2, y, color)

    def _draw_slice(self, angle1, angle2, y, color):
        r_inner = self.radius
        r_outer = self.radius + 5  
        glColor3fv(color)
        glBegin(GL_QUADS)
        # frente
        glVertex3f(math.cos(angle1)*r_inner, y, math.sin(angle1)*r_inner)
        glVertex3f(math.cos(angle2)*r_inner, y, math.sin(angle2)*r_inner)
        glVertex3f(math.cos(angle2)*r_outer, y+self.height_per_level, math.sin(angle2)*r_outer)
        glVertex3f(math.cos(angle1)*r_outer, y+self.height_per_level, math.sin(angle1)*r_outer)
        # trás
        glVertex3f(math.cos(angle1)*r_inner, y, math.sin(angle1)*r_inner)
        glVertex3f(math.cos(angle1)*r_outer, y+self.height_per_level, math.sin(angle1)*r_outer)
        glVertex3f(math.cos(angle2)*r_outer, y+self.height_per_level, math.sin(angle2)*r_outer)
        glVertex3f(math.cos(angle2)*r_inner, y, math.sin(angle2)*r_inner)
        # laterais
        glVertex3f(math.cos(angle1)*r_outer, y+self.height_per_level, math.sin(angle1)*r_outer)
        glVertex3f(math.cos(angle2)*r_outer, y+self.height_per_level, math.sin(angle2)*r_outer)
        glVertex3f(math.cos(angle2)*r_outer, y, math.sin(angle2)*r_outer)
        glVertex3f(math.cos(angle1)*r_outer, y, math.sin(angle1)*r_outer)

        glVertex3f(math.cos(angle1)*r_inner, y+self.height_per_level, math.sin(angle1)*r_inner)
        glVertex3f(math.cos(angle2)*r_inner, y+self.height_per_level, math.sin(angle2)*r_inner)
        glVertex3f(math.cos(angle2)*r_inner, y, math.sin(angle2)*r_inner)
        glVertex3f(math.cos(angle1)*r_inner, y, math.sin(angle1)*r_inner)
        glEnd()
