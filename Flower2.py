import turtle

p = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
s.title("Flower")
p.speed(0)
p.pensize(1.5)
colors = (
    "#FFB6C1", "#FFB6C1", "#FFB6C1",
    "#F48FB1", "#E88BAA",
    "#C94C78", "#C94C78",
    "#70243F", "#70243F",
    "#4A1028", "#4A1028"
)
for n in range(11):
    p.pencolor(colors[n])

    for x in range(8):
        for i in range(2):
            p.circle(60 + n*10, 90)
            p.left(90)

        p.left(45)
        
    p.penup()
    p.forward(1)
    p.pendown()
p.hideturtle()
s.mainloop()
