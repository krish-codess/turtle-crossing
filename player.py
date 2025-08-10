from turtle import *


class Player(Turtle):

    def __init__(self):
        super().__init__()
        #self.create()

    def create(self):
        self.shape("turtle")
        self.color("white")
        #self.pencolor("white")
        self.penup()
        self.left(90)
        self.goto(x=0, y=-180)

    def up(self):
        self.forward(20)

    def down(self):
        self.backward(20)

    def rightt(self):
        self.right(90)

    def leftt(self):
        self.left(90)