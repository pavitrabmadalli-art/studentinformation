name = input("Enter a Name: ")
usn = int(input("Enter USN: "))
college = input("Enter College name: ")
city = input("Enter the city: ")
subjects = input("Enter the subjects: ")
for i in range(1, 6):
    marks = int(input(f"Enter marks for subjects {i}: "))
    if i == 1:
        marks1 = marks
    elif i == 2:
        marks2 = marks
    elif i == 3:
        marks3 = marks
    elif i == 4:
        marks4 = marks
    elif i == 5:
        marks5 = marks
total = marks1 + marks2 + marks3 + marks4 + marks5


print("\n---Student Information---")
print("Name: ",name)
print("USN: ",usn)
print("College: ",college)
print("City: ",city)
print("Subjects: ",subjects)
print("Total Marks: ",total)

