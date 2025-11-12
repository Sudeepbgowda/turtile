from turtle import *
speed(0)
bgcolor("black")
colors = ['green' , 'red']
hideturtle()
for i in range(100):
    goto(0,0)
    color(colors[i%2])
    forward(130)
    left(3)
    right(10)
    circle(10)
    forward(130)
    right(180)
    