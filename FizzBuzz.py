def validate(function):
    def wrapper (n):
        if not isinstance(n, int):
            raise TypeError ("The n should be an integer number.")
        elif n <= 0:
            raise ValueError("The number should be more than 0.")
        return function (n)
    return wrapper

@validate
def fizz_buzz (n):
    for i in range (1,n+1):
        if i%5==0 and i%3==0:
            print ('FizzBuzz')
        elif i%3==0:
            print ('Fizz')
        elif i%5==0:
            print ('Buzz')
        else:
            print (i)

try:
    fizz_buzz(30)
except (TypeError, ValueError) as e:
    print(e)