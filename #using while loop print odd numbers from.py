#using while loop print odd numbers from 1 to N
n = int(input("Enter n value: "))
i = 1
while i <= n:
    if not (i %2 == 0):
        print(i)
    i += 1