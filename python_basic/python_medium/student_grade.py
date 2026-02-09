name = input("Enter student name: ")
grade = int(input("Enter marks: "))
if grade >= 80:
    grade = "A"
elif grade >= 70:
    grade = "B"
elif grade >= 60:
    grade = "C"
elif grade >= 50:
    grade = "D"
else:
    grade = "F"
    print(name, "has grade", grade)
