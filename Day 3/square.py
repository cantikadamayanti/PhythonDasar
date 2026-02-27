import turtle
def drawSquare ( ttl , x , y , legth ):
    ttl.penup () # raise the pen
    ttl.goto (x , y) # move to starting position
    ttl.setheading (0) # point turtle east
    ttl.pendown () # lower the pen
    for count in range (4) : # draw 4 sides :
        ttl.forward ( legth ) # move forward length :
        ttl.right (90) # turn right 90 degees
    ttl.penup () # raise the pen

Bob = turtle . Turtle () # our turtle is named Bob
Bob.speed (10) # make Bob crawl fast
Bob.pensize (3) # line widht of 3 pixels
drawSquare ( Bob , 0, 0, 100 ) # pixels
# with side length 100
turtle . done () # keep drawing showing