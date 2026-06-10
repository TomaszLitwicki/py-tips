from functools import lru_cache

class Validation:
    @staticmethod
    def integer(func):
        def wrapper(n):
            if not isinstance(n, int):
                raise TypeError ("n musi być liczbą całkowitą.")
            return func(n)
        return wrapper

    @staticmethod
    def plus (func):
        def wrapper (n):
            if n < 0:
                raise ValueError ('Ten ciąg nie istnieje dla ujemnych liczb.')
            return func(n)
        return wrapper

class Sequence:
    @staticmethod
    @Validation.integer
    @Validation.plus
    def fibonacci(n):
        return Sequence._fibonacci_recursive(n)

    @staticmethod
    @lru_cache(maxsize=None)
    def _fibonacci_recursive(n):
        if n < 2:
            return n
        else:
            return Sequence._fibonacci_recursive(n-2) + Sequence._fibonacci_recursive(n-1)

    @staticmethod
    @Validation.integer
    @Validation.plus
    def silnia (n):
        return Sequence._silnia_recursive(n)

    @staticmethod
    def _silnia_recursive(n):
        if n < 2:
            return 1
        else:
            return n * Sequence._silnia_recursive(n - 1)

class Sorting:
    @staticmethod
    def bubble_sort (arr):
        l = len(arr)
        for  i in range(l-1):
            swapped = False
            print(f'iteracja numer {i+1}')
            for j in range (l-i-1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr [j]
                    swapped = True
                    print (arr)
            if not swapped:
                break
        return arr


if __name__ == '__main__':
    try:
        # print(Sequence.silnia('pop'))
        print(Sequence.fibonacci(40))
        # print(lista := [1,0, 2,3,4])
        # lista = Sorting.bubble_sort(lista)
        # print(f'WYNIK:{lista}')
    except (TypeError, ValueError) as e:
        print(f'Błąd!!!\n{e}')