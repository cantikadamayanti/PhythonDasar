import turtle

t = turtle.Turtle()
t.left(90)
t.speed(0)

def tree(panjang):
    if panjang < 5:
        return
    t.forward(panjang)
    t.left(30)
    tree(panjang * 0.7)
    t.right(60)
    tree(panjang * 0.7)
    t.left(30)
    t.backward(panjang)

tree(100)
turtle.done()