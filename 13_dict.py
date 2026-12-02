#Dictionary is a collection of keys-value pairs
#syntax
a = {
"key": "value",
"harry": "code",
"marks": 100,
"list": [1, 2, 9]
}
print(a, type(a))
print(a["key"]) # Output: "value"
print(a["list"]) # Output: [1, 2, 9]
print(a["marks"]) #Output: 100

# It is unordered.
# It is mutable.
# It is indexed.
# Cannot contain duplicate keys.

#methods
b = {
    "name":"harry", 
    "from":"india",
    "marks":[92,98,96]
    }

b.keys() #returs all keys 
b.values() #returs all values 
b.items() #Returns a list of (key,value) tuples.
b.keys() #Returns a list containing dictionary's keys.
b.update({"from": "Uttar pradesh", "freinds": 2}) #Updates the dictionary with supplied key-value pairs.
b.get("name") #Returns the value of the specified keys.

#more methods from chatgpt