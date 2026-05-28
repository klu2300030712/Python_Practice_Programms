#if elif elif else statement
# Decision making
w = input("give w: ")
time_of_day = "night"
if w == "sunny":
    print("play cricket")   
elif w == "rainy":
    print("play indoor game")
elif w == "snowy" and time_of_day == "night":
    print("stay warm and drink hot chocolate")
else:
    print("play with robot game")
