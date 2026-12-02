#Set is a collection of non-repetitive elements

d = {} #empty dictionary

s = {1, 5, 34, 5, 5, "kushal"}
print(s) # no repetitive value will be print
s = set() # empty set


#methods
e = {1,8,2,3}
e.add(23) # add at last
len(e)#Returns 4, the length of the set
e.remove(8)#Updates the set s and removes 8 from s.
e.pop()#Removes an arbitrary element from the set and return the element removed.
e.clear()#empties the set s.
e.union({8,11})#Returns a new set with all items from both sets.
e.intersection({8,11})#Returns a set which contains only item in both sets {8}

#set union intersection
s1 = {1, 45, 6, 78}
s2 = {7, 8, 1, 78}

print(s1.union(s2))
print(s1.intersection(s2))

#more methods