import turtle
import tkinter as tk
screen = turtle.Screen()
screen.bgcolor('red')
turtle.speed(100)
turtle.bgcolor('black')
turtle.pensize(10)
def func():
 for i in range(200):
        turtle.right(1)
        turtle.forward(1)
        
def draw_heart():
                     turtle.color('red','pink')
                     turtle.begin_fill()
                     turtle.left(140)
                     turtle.forward(111.65)
                     func()
                     turtle.left(120)
                     func()
                     turtle.forward(111.65)
                     turtle.end_fill()
                     turtle.hideturtle()
                     screen.mainloop()
                     turtle.end()
                     turtle.done()
draw_heart()
            
                     
        