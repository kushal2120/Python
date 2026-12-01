#list - Python lists are containers to store a set of values of any data type
freinds = ["Apple","orange", 5, 434.7, False, "kushal"]
#list indexing
l1 = [7,9,"harry"]
print(l1)
l1[0] # 7
l1[1] # 9
l1[2] = 0 #unlike strings lists are mutable, we can change
l1[0:2] # [7,9]  # list slicing

 #list methods
l1 = [1,8,7,2,21,15]
l1.sort() #updates the list to [1,2,7,8,15,21]
l1.reverse() #updates the list to [15,21,2,7,8,1]
l1.append(8) #adds 8 at the end of the list
l1.insert(3,8) #This will add 8 at 3 index
l1.pop(2) #Will delete element at index 2 and return its value.
l1.remove(21) #Will remove 21 from the list.

