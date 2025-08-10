from car_manager import *
from player import *
from scorecard import *
import time

screen = Screen()
screen.setup(width=500, height=400)
screen.title("Turtle Crossing Game")
screen.tracer(0)
screen.bgcolor("black")

cars = Cars()
player = Player()
scorecard = Score()
screen.listen()

screen.onkeypress(player.up, "Up")
screen.onkey(player.down, "Down")
screen.onkey(player.rightt, "Right")
screen.onkey(player.leftt, "Left")

game_is_on = True
player.create()
s=1
p=1

while game_is_on:

    time.sleep(0.1)
    screen.update()

    cars.make_a_car()
    cars.move(s)

    # Detecting a squish
    for car in cars.cars:
        if car.distance(player) < 20:
            game_is_on = False
            scorecard.game_over()

        if player.ycor() > 180:
            scorecard.increase()
            s += 1  # increasing speed
            p += 1  # increasing cars generated
            player.create()

screen.exitonclick()
screen.mainloop()



