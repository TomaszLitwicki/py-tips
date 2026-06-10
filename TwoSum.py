lista = [4, 3, 6, 8, 7]
cel = 12

def two_sum_force (lista, cel):
    print ('WERSJA ŁOPATOLOGICZNA:')
    n = len(lista)
    wynik = False
    for i in range(n):
        for j in range(i+1,n):
            if lista[i]+lista[j] == cel:
                print (f'liczba {lista[i]} spod indeksu {i}\n'
                        f'liczba {lista[j]} spod indeksu {j}\n'
                        f'dają sumę {cel}')
                wynik = True
    return wynik


def two_sum_elephant (lista, cel):
    print('WERSJA SŁONIKOWA:')
    seen = {}
    wynik = False
    for idx,val in enumerate(lista):
        need = cel - val
        if need in seen:
            print(f'liczba {need} spod indeksu {seen[need]}\n'
                  f'liczba {val} spod indeksu {idx}\n'
                  f'dają sumę {cel}')
            wynik = True
        seen[val] = idx
    return wynik

#
if not two_sum_force(lista, cel):
    print('BRAK WYNIKÓW')
if not two_sum_elephant(lista, cel):
    print('BRAK WYNIKÓW')
