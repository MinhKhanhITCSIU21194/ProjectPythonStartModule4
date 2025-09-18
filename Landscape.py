from turtle import *
from City import *

# Set up the screen
setup(800, 600)
bgcolor("light blue")
speed(100)

# Draw the landscape
penup()
goto(-400, -150)
pendown()
begin_fill()
color("green")
forward(800)  # width
right(90)
forward(300)  # height
right(90)
forward(800)  # width back
right(90)
forward(300)  # height back
right(90)
end_fill()
buildings(-350, -150,350, 600, 'dark grey')
buildings(-350,-150,100, 300,'light grey')
buildings(-200,-150,200, 400,'grey')
tree(100,-150,20,60)
tree(150,-150,20,80)
tree(200,-150,20,70)
tree(300,-150,30,90)
tree(350,-150,25,75)
tree(350,-150,20,60)
tree(400,-150,15,50)
sun(250,200,30)

# Keep the window open
exitonclick()