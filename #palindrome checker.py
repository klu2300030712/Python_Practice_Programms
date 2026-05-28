#palindrome checker.py
s = input("Give a string: ")
reverse = s[::-1]
if(reverse == s):
    print("It is apalindrome.")
else:
    print("It is not a palindrome.")