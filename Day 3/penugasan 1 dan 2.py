import turtle

t = turtle.Turtle()
t.speed(0)

# Fungsi Persegi Panjang
def persegi_panjang(panjang, lebar, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(2):
        t.forward(panjang)
        t.left(90)
        t.forward(lebar)
        t.left(90)
    t.end_fill()

# Fungsi Segitiga
def segitiga(sisi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

# Fungsi Trapesium
def trapesium(a, b, tinggi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(a)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(b)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.end_fill()

# Fungsi Jajar Genjang
def jajar_genjang(panjang, tinggi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(panjang)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.forward(panjang)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.end_fill()

# Fungsi Segilima
def segilima(sisi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for i in range(5):
        t.forward(sisi)
        t.left(72)
    t.end_fill()

# Posisi & Gambar
t.penup()
t.goto(-300, 100)
t.pendown()
persegi_panjang(120, 80, "red")

t.penup()
t.goto(-100, 100)
t.pendown()
segitiga(100, "yellow")

t.penup()
t.goto(100, 100)
t.pendown()
trapesium(120, 80, 80, "green")

t.penup()
t.goto(-200, -100)
t.pendown()
jajar_genjang(120, 80, "blue")

t.penup()
t.goto(50, -100)
t.pendown()
segilima(80, "purple")

turtle.done()