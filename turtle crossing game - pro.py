from turtle import Turtle, Screen
import random


screen= Screen()
colors = ['violet','Indigo','Blue','Green','Yellow','Orange','Red','Cyan','Magenta','Pink','Purple','white']
screen.setup(width=1000,height=1000)
screen.title("Welcome To Turtle Racing Game")
screen.bgcolor("Black")

# umpire

ump = Turtle()
ump.ht()
ump.up()
ump.color('white')
ump.goto(-350,400)
ump.ht()
score = 0
ump.write(f"Level: {score}",font=('Times New Roman',15,'normal'))

def up_score():
    global score
    ump.clear()
    score+=1
    ump.write(f"Level: {score}",font=('Times New Roman',15,'normal'))



# draw boundry

boun = Turtle()
boun.up()
boun.speed('fastest')
boun.pencolor('white')
boun.goto(-450,-450)
boun.seth(0)
boun.down()
for l in range(4):
    boun.fd(900)
    boun.lt(90)
    boun.ht()


##Cars

speed = 1

turtles_list = []
for y in range(2):
    for x in colors:
        new_t = Turtle()
        new_t.ht()
        new_t.speed('fastest')
        new_t.shape("square")
        new_t.color(x)
        new_t.up()
        new_t.resizemode('user')
        new_t.shapesize(1,5,1)
        new_t.goto(random.randint(-400,400),random.randint(-350,350))
        new_t.st()
        new_t.speed(speed)
        turtles_list.append(new_t)


# player turtle

tim = Turtle()
tim.shape('turtle')
tim.up()
tim.color('white')

def get_ready():
    tim.ht()
    tim.goto(0,-380)
    tim.st()
    tim.seth(90)

def fd():
    tim.fd(1)

def bk():
    tim.bk(1)

def lt():
    tim.lt(90)

def rt():
    tim.rt(90)



## initializing game

get_ready()
screen.listen()
screen.onkeypress(fd,'Up')
# screen.onkeypress(bk,'Down')
# screen.onkeypress(lt,'Left')
# screen.onkeypress(rt,'Right')

race_on = True
fd_step = 10

while race_on:
    for cars in turtles_list:
        
        #termination def
        if tim.distance(cars)<70 and cars.ycor()-15<tim.ycor()<cars.ycor()+15:
            race_on=False
            print(f"Your highest score is: {score}")
        
        #keeping cars moving
        cars.fd(fd_step) #fd_step

        # turning at the boundary
        if cars.xcor()>400:
            cars.ht()
            cars.speed("fastest")
            old_x = cars.xcor()
            cars.setx(-400)
            cars.st()
            cars.speed(speed)
        
        #Levelup
        if tim.ycor()>400:
            get_ready()
            up_score()
            speed +=0.66
            fd_step+=0.1
            for each_turtle in turtles_list:
                each_turtle.speed(speed)
            if score==15:
                # race_on = False
                boun.up()
                boun.goto(0,0)
                boun.write("You Won!",font=('Times New Roman',15,'normal'))


screen.exitonclick()