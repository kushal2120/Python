a = "kushal" #double quote
b = 'kushal' #single quote
c = '''kushal''' #triple quotes

#slicing in string
name = "kushal" #5 length
#index = 0 1 2 3 4 - left to write
#index - -5 -4 -3 -2 -1 - write to left

nameShort = name[0:3] #start from index 0 all the way 3 (excluding 3)
print(nameShort) #kus

character1 = name[1]
print(character1) #u


#negative slicing
print(name[-4:-1])
print(name[1:4])

print(name[:4]) #is same as print(name[0:4])
print(name[1:]) #is same as print(name[1:5])


#slicing with skip value
x = "0123456789"
print(a[1:7:3]) #14

word = "amazon"
print(word[1:6:2]) #"mzn"

y = "abcdefghijklmnopqrstuvwxyz"
print(y[1:9:4]) 

#str function
name = "kushal"
print(len(name)) #5
print(name.endswith("hal")) #true
print(name.startswith("na")) #false
print(name.capitalize()) #Kushal
#more most used string function in python - chatgpt

#escape sequence
#\n - newline
#\" \" - double quote inside double quote
#\t - tab
a = "kushal is a good boy\nbut not a bad \"boy\""
print(a)

#practice
#1.Write a python program to display a user entered name followed by Good Afternoon using input() function
name = input("Enter yor name: ")
print(f"Good afternoon, {name}")

#2.Write a program to fill in a letter template given below with name and date.
letter = '''Dear <|Name|>,
You are selected!
<|Date|>'''
print(letter.replace("<|Name|>", "Kushal")).replace("<|Date|>", "24 December 2026")

#3. Write a program to detect double space in a string.
name = "Kushal is a good  boy and"
print(name.find(" "))

#4. Replace the double space from problem 3 with single spaces.
name = "Kushal is a good  boy and  "
print
print(name.replace("  ", " " ))
print(name) #string are immutable which means that you cannot change them by functions on them

#5. Write a program to format the following letter using escape sequence characters.
letter = "Dear Harry,\n\tThis python course is nice.\nThanks!"
print(letter)
