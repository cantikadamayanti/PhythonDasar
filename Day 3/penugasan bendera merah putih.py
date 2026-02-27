import turtle

t = turtle.Turtle()
t.speed(0)

# Merah
t.fillcolor("red")
t.begin_fill()
for i in range(2):
    t.forward(300)
    t.left(90)
    t.forward(100)
    t.left(90)
t.end_fill()

# Putih
t.left(90)
t.forward(100)
t.right(90)

t.fillcolor("white")
t.begin_fill()
for i in range(2):
    t.forward(300)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()

turtle.done()