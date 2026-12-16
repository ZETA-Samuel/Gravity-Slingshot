# import pygame

class Formula:

    def __init__(self):
        self.G = 1  # ---------- 6.67 * 10**(-11)

    def gravitation(self,M,m,r):
        F = (self.G*M*m)/(r**2)
        return F

    def distance(self,r1,r2):
        x = r2[0] - r1[0]
        y = r2[1] - r1[1]

        dis = (x**2 + y**2)**1/2

        return dis