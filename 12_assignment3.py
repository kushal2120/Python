# 1. Write a program to store four fruits in a list entered by the user.
marks = []
f1 = input("enter marks here: ")
marks.append(f1)
f2 = input("enter marks here: ")
marks.append(f2)
f3 = input("enter marks here: ")
marks.append(f3)
f4 = input("enter marks here: ")
marks.append(f4)

print(marks)

# 2. Write a program to accept marks of 4 students and display them in a sorted manner.
marks = []
f1 = int(input("enter marks here: "))
marks.append(f1)
f2 = int(input("enter marks here: "))
marks.append(f2)
f3 = int(input("enter marks here: "))
marks.append(f3)
f4 = int(input("enter marks here: "))
marks.append(f4)

marks.sort()
print(marks)

# 3. Check that a tuple type cannot be changed in python.
a = (34,3422,"kushal")
a[2] = "harry" 

# 4. Write a program to sum a list with 4 numbers.
l = [24,34,322,499]
print(sum(l))

# 5. Write a program to count the number of zeros in the following tuple
a = (7, 0, 8, 0, 0, 9)
n = a.count(0)
print(n)