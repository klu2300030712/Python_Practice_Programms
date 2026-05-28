#Grade calculator.py
m = int(input("Enter math marks: "))
s = int(input("Enter science marks: "))
e = int(input("Enter english marks: "))
total_marks = m + s + e
average = total_marks / 3
percentage = (total_marks / 300) * 100
if percentage >= 90: 
    grade = 'A'
elif percentage >= 80 and percentage <= 90:
    grade = 'B'
elif percentage >= 70 and percentage <= 80:
    grade = 'C'
elif percentage >= 60 and percentage <= 70:
    grade = 'D'
else:
    grade = 'p'
print(f"Total_marks: {total_marks} \nAverage: {average} \ngrade: {grade}")