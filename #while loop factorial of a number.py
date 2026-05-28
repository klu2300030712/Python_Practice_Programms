#while loop factorial of a number
n = int(input("Entre n value: "))
factorial = 1
while n > 0:
    factorial = factorial * n
    n -= 1
    print(factorial)