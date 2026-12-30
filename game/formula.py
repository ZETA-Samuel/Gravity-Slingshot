import math
from pygame.math import Vector2

class Formula:

    def __init__(self):
        self.G = 20000  # ---------- 6.67 * 10**(-11)

    def gravitation(self,M,m,r):
        F = (self.G*M*m)/(r**2)
        return F

    def distance(self,r1,r2):
        # x = r2[0] - r1[0]
        # y = r2[1] - r1[1]

        # dis = (x**2 + y**2)**(1/2)
        # return dis

        return math.hypot(r2[0] - r1[0], r2[1] - r1[1])

    def attraction(self, pos_a, pos_b, mass_a, mass_b, min_dist=1.0):

        offset = Vector2(pos_b) - Vector2(pos_a)
        r = max(offset.length(), min_dist)
        direction = offset / r
        return direction * self.gravitation(mass_a, mass_b, r)
