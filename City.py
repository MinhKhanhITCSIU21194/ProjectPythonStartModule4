from turtle import *
def buildings(x, y, width, height, clr):
    color(clr)
    pensize(2)
    penup()
    goto(x, y)
    pendown()
    begin_fill()
    for i in range(4):
        if i % 2 == 0:
            forward(width)
        else:
            forward(height)
        left(90)
    end_fill()
    pensize(1)
    color("white")
    penup()
    goto(x + 0.3 * width, y)  
    pendown()
    begin_fill()
    for i in range(4):
        if i % 2 == 0:
            forward(0.4 * width)
        else:
            forward(height / 8)
        left(90)
    end_fill()
    color("white")
    num_windows = 5
    for i in range(num_windows):
        win_y = y + (i + 1) * height / (num_windows + 1) 
        penup()
        goto(x + 0.15 * width, win_y)
        pendown()
        begin_fill()
        for j in range(4):
            if j % 2 == 0:
                forward(0.7 * width)
            else:
                forward(height / (num_windows + 1) * 0.8)
            left(90)
        end_fill()
    hideturtle()
def tree(x,y,width,height):
    color('brown')
    penup()
    goto(x,y)
    pendown()
    begin_fill()
    for i in range(4):
        if i%2 == 0:
            forward(width)
        else:
            forward(height)
        left(90)
    end_fill()
    penup()
    goto(x+width/2,y+height)
    color('dark green')
    pensize(10)
    pendown()
    begin_fill()
    circle(2*width)
    end_fill()
    hideturtle()
def sun(x,y,width):
    penup()
    goto(x,y)
    color('orange')
    pendown()
    begin_fill()
    for i in range(18):
        forward(width*2)
        left(20)
        forward(width*2)
        right(160)
    end_fill()
    hideturtle()
