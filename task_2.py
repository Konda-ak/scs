print('Введите расстояние в км')
a=int(input())
print('Введите расстояние в метрах')
b=int(input())
a=a*100
if a>b:
    print(b)
else:
    print(a)