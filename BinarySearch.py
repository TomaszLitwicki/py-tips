#Trust the process!
import random
def binary_search (lista, target):
    left = 0
    right = len(lista)

    while right > left:
        middle = (right + left) // 2
        if lista[middle] == target:
            return middle
        elif lista[middle] > target:
            right = middle
        elif lista[middle] < target:
            left = middle + 1
    return None

lista = [random.randint(0,100) for i in range(0,10)]
lista.sort()
print (lista)
target = random.randint(0,100)
print(target)
wynik = binary_search(lista, target)
if wynik is not None:
    print (f'Znalazłem!\nLiczba{target}\nznajduje się pod indeksem {wynik}')
else:
    print ('Nie znalazłem szukanej wartości w tym zbiorze')