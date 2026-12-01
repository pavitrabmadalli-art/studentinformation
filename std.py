name = input("Enter a Name: ")
usn = int(input("Enter USN: "))
college = input("Enter College name: ")
city = input("Enter the city: ")
subjects = input("Enter the subjects: ")
for i in range(1):
    marks1 = int(input("Enter marks1: "))
    marks2 = int(input("Enter marks2: "))
    marks3 = int(input("Enter marks3: "))
    marks4 = int(input("Enter marks4: "))
    marks5 = int(input("Enter marks5: "))
total = marks1 + marks2 + marks3 + marks4 + marks5


print("\n---Student Information---")
print("Name: ",name)
print("USN: ",usn)
print("College: ",college)
print("City: ",city)
print("Subjects: ",subjects)
print("Total Marks: ",total)

