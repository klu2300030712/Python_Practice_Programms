#swaping of 2 variables without using temporary variables
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
def swap(a,b):
    a = a + b
    b = a - b
    a = a - b
    print(f"value of a is: {a}")
    print(f"value of b is: {b}")
swap(5,10)
swap(10,5)
swap(20,30)