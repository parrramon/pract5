num = int(input("Введите число: "))

lastone = num % 10
lasttwo = num % 100

if 5<= lasttwo <=19:
    print (num, 'попугаев')
else:
    if lastone == 1:
        print (num, 'попугай')
    elif 2<= lastone <= 4:
        print (num, 'попугая')
    else:
        print(num, 'попугаев')
