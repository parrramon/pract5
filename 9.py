one, two, three = map(int, input('Введите высоты: ').split())
if one >= two and one >= three:
    if two >= three:
        print(one, two, three)
    else:
        print(one, three, two)
elif two >= three and two >= one:
    if three >= one:
        print(two, three, one)
    else:
        print(two, one, three)
else:
    if one >= two:
        print(three, one, two)
    else:
        print(three, two, one)
