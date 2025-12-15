import turtle
import random

ekran=turtle.Screen()

ekran.bgcolor("black")
ekran.setup(600,600)
ekran.tracer(0)

kalem=turtle.Turtle()
kalem.pensize(20)
kalem.shape("square")
kalem.color("white")
kalem.direction="stop"


yem=turtle.Turtle()
yem.pensize(20)
yem.shape("circle")
yem.color("red")
yem.up()
yem.goto(0,100)



def yemi_ye():
    if kalem.distance(yem)<=20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        yem.up()
        yem.goto(x,y)
        yem.down()

def yukari():
    if kalem.direction !="down":
        kalem.direction="up"

def asagi():
    if kalem.direction !="up":
        kalem.direction="down"

def sag():
    if kalem.direction !="left":
        kalem.direction="right"

def sol():
    if kalem.direction !="right":
        kalem.direction="left"


def hareket():
    x = kalem.xcor()
    y=kalem.ycor()
    if kalem.direction=="up":
        yemi_ye()
        kalem.up()
        kalem.goto(x,y+20)
        kalem.down()
    if kalem.direction=="down":
        yemi_ye()
        kalem.up()
        kalem.goto(x,y-20)
        kalem.down()
    if kalem.direction=="left":
        yemi_ye()
        kalem.up()
        kalem.goto(x-20,y)
        kalem.down()


    if kalem.direction=="right":
        yemi_ye()
        kalem.up()
        kalem.goto(x+20,y)


def oyun():
    hareket()
    ekran.ontimer(oyun,100)
    ekran.update()
oyun()








#kalem tanımlaması





ekran.listen()
ekran.onkeypress(yukari,"Up")
ekran.onkeypress(asagi,"Down")
ekran.onkeypress(sag,"Right")
ekran.onkeypress(sol,"Left")

turtle.goto(-290,270)
turtle.color("white")
turtle.write("puan:")
turtle.done()