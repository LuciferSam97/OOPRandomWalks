import random as rnd
import turtle as t
import numpy as np

class StoProcess:

    def __init__(self, dx : int, dy : int, count : int, colour : str="red"):
        self.dx = dx
        self.dy = dy
        self.count = count
        self.colour = colour
        self.random_source = rnd.random


    def walk(self):
        t.penup()
        t.forward(300)
        t.pendown()
        t.backward(600)
        t.penup()
        t.left(90)
        t.forward(300)
        t.pendown()
        t.right(180)
        t.forward(600)
        t.left(180)
        t.penup()
        t.forward(300)
        t.right(90)
        t.pendown()

        angle = np.arctan(self.dy / self.dx)
        angle = np.rad2deg(angle)
        t.color(self.colour)
        step_distance = np.sqrt(np.square(self.dx) + np.square(self.dy))

        for i in range(1, self.count):
            source = self.random_source()
            if source < 0.5:
                t.right(angle)
                t.forward(step_distance)
                t.left(angle)

            elif source > 0.5:
                t.left(angle)
                t.forward(step_distance)
                t.right(angle)



