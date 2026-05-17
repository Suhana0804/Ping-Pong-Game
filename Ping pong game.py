import turtle
import random
red=turtle.Turtle()
blue=turtle.Turtle()
ball=turtle.Turtle()
pen=turtle.Turtle()
pen.penup()
pen.sety(300)
pen.hideturtle()
l=0
r=0
c=turtle.Screen()
c.title("Ping-Pong Game")
c.bgcolor("Yellow")
red.shape("square")
blue.shape("square")
red.shapesize(5,2)
blue.shapesize(5,2)
red.color("red")
blue.color("blue")
red.penup()
red.setx(-800)
blue.penup()
blue.setx(800)
ball.shape("circle")
ball.color("green")
ball.penup()
ball.dx=5
ball.dy=5
pen.write(f"Left_Player:{l}   Right_Player:{r}",align="center",font=("Times New Roman",40))
def rup():
    y=red.ycor()
    y=y+30
    red.sety(y)
def rdown():
    y=red.ycor()
    y=y-30
    red.sety(y)
c.listen()
c.onkey(rup,"q")
c.onkey(rdown,"w")
def lup():
    y=blue.ycor()
    y=y+30
    blue.sety(y)
def ldown():
    y=blue.ycor()
    y=y-30
    blue.sety(y)
c.listen()
c.onkey(lup,"a")
c.onkey(ldown,"s")
while True:
    ball.setpos(ball.xcor()+ ball.dx,ball.ycor()+ ball.dy)
    if red.ycor()-50<=ball.ycor()<=red.ycor()+50 and red.xcor()-10<=ball.xcor()<=red.xcor()+10: 
        l=l+1
        ball.dy=ball.dy*-1
        ball.dx=ball.dx*-1
    elif blue.ycor()-50<=ball.ycor()<=blue.ycor()+50 and blue.xcor()-10<=ball.xcor()<=blue.xcor()+10:
        r=r+1
        ball.dy=ball.dy*-1
        ball.dx=ball.dx*-1
##    if ball.ycor()<=-400 or ball.ycor()>=400 or ball.xcor()<=-900 or ball.xcor()>=900 :
##        ball.dy=ball.dy*-1
##        ball.dx=ball.dx*-1
##    elif ball.xcor()<=-400 or ball.xcor()>=400:
##        ball.dx=ball.dx*-1
    if ball.ycor()<=-400:
        ball.sety=-400
        ball.dy=ball.dy*-1
    elif ball.ycor()>=400:
        ball.sety=400
        ball.dy=ball.dy*-1
    elif ball.xcor()<=-900:
        ball.setx=-900
        ball.dx=ball.dx*-1
    elif ball.xcor()>=900:
        ball.setx=900
        ball.dx=ball.dx*-1
    pen.undo()
    pen.write(f"Left_Player:{l}   Right_Player:{r}",align="center",font=("Times New Roman",40))
    if l==5:
        pen.undo()
        pen.write("Red player won the game!!!",align="center",font=("Times New Roman",30))
        break
    elif r==5:
        pen.undo()
        pen.write("Blue player won the game!!!",align="center",font=("Times New Roman",30))
        break







    

