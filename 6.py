d1 = int(input('Число в первый день: '))
d2 = int(input('Число во второй день: '))
d3 = int(input('Число в третий день: '))

if d1 == d2 == d3:
    print(3)
elif d1 == d2 or d2 == d3 or d3 == d1:
    print(2)
else:
    print(0)
