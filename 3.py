num = int(input("Введите четырёхзначное число: "))

n1 = num//1000
n2 = (num//100)%10
n3 = (num//10)%10
n4 = num%10

mun = n4*1000 + n3*100 + n2*10 + n1

if mun == num:
    print('настоящее')

else:
    print('кривое')

