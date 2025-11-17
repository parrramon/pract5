N = int(input('Введите количество кнатов: '))
galleon = N//(17*29)
ostatok = N%(17*29)
sikl = ostatok//29
knat = ostatok%29

if galleon > 0:
    print(galleon, 'галлеонов')
if sikl > 0:
    print(sikl, 'сиклей')
if knat > 0:
    print(knat, 'кнатов')
