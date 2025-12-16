import random as rnd
import numpy as np
import turtle as t
from turtle_processes import StoProcess


X_INTERVAL = 10
Y_INTERVAL = 20
t.speed(100)

def plot_axes():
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


def plot_process(count : int, colour : str ='red', x_interval=X_INTERVAL, y_interval=Y_INTERVAL):
    angle = np.arctan(y_interval/x_interval)
    angle = np.rad2deg(angle)
    t.color(colour)
    step_distance = np.sqrt(x_interval*x_interval + y_interval*y_interval)

    for i in range(1, count):
        source = rnd.random()
        if source < 0.5:
            t.right(angle)
            t.forward(step_distance)
            t.left(angle)

        elif source > 0.5:
            t.left(angle)
            t.forward(step_distance)
            t.right(angle)


# plot_axes()
# plot_process(x_interval=1, y_interval=4, count=600)
process = StoProcess(dx=1, dy=4, count=600, colour='red')
process.walk()
t.Screen().exitonclick()