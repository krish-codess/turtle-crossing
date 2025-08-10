from turtle import *
import random

turtle_colours = ["Red", "Blue", "Green", "Orange", "Purple", "White"]


class Cars(Turtle):

    def __init__(self):
        super().__init__()
        self.cars = []

    def make_a_car(self):

        random_chance = random.randint(1, 6)
        if random_chance == 1:
            car = Turtle()
            car.shape("square")
            car.shapesize(stretch_wid=1, stretch_len=2)
            car.color(random.choice(turtle_colours))
            car.penup()
            car.width(100)
            p = random.randint(-180, 180)
            car.goto(x=-270, y=p)
            self.cars.append(car)

    def move(self,s):
        for car in self.cars:
            car.forward(10)
            car.speed(s)

