#Q1. Write a program to input student name & marks of 3 subjects. 
# Print name & percentage in output. 
# studentName = input("Enter your name: ")
# hindiMarks = input("Enter hindi marks: ")
# mathsMarks = input("Enter maths  marks: ")
# scienceMarks = input("Enter science marks: ")

# percentage = ((int(hindiMarks) + int(mathsMarks) + int(scienceMarks))/300)*100
# print(f"The result of {studentName} is {int(percentage)}%. Well done!")

# #optimized solution
# print("Percentage calculator")
# studentName = input("Enter your name: ")
# hindiMarks = int(input("Enter hindi marks: "))
# mathsMarks = int(input("Enter maths  marks: "))
# scienceMarks = int(input("Enter science marks: "))

# percentage = ((hindiMarks + mathsMarks + scienceMarks)/300)*100
# print(f"The result of {studentName} is {int(percentage)}%. Well done!")

# Q2: Write a program that collects multiple types of data to store in a dictionary and print output.
userData = {}

#input from user
userData['name'] = input("Enter your name: ")
userData['age'] = int(input("Enter your age: "))
userData['height'] = float(input("Enter your height: "))
userData['student'] = input("Are you a student (yes/no): ")

print(userData)