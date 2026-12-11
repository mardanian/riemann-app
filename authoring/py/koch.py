# Koch snowflake with turtle graphics
import turtle

def koch(length, depth):
    if depth == 0:
        turtle.forward(length)
    else:
        for angle in (60, -120, 60, 0):
            koch(length / 3, depth - 1)
            turtle.left(angle)

turtle.speed(0)
turtle.penup()
turtle.goto(-75, 43)
turtle.pendown()
for side in range(3):
    koch(150, 3)
    turtle.right(120)
turtle.hideturtle()
