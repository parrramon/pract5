xc = int(input('Введите Х центра: '))
yc = int(input('Введите У центра: '))
r = int(input('Введите радиус: '))
x = int(input('Введите Х точки: '))
y = int(input('Введите У точки: '))

from turtle import *
shape("turtle")
pensize(1)
pu()
goto(xc,yc-r)
pd()
circle(r)
pu()

goto(x,y)
color('red')
pd()
dot()

pu()
goto(xc-r,yc-r-25)

if (xc - x)**2 + (yc - y)**2 < r**2:
    write("Точка внутри окружности")
elif (xc - x)**2 + (yc - y)**2 > r**2:
    write("Точка вне окружности")
else:
    write("Точка на окружности")
hideturtle()
done()