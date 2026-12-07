# Dictionary Methods / Operations 

data = {"a":"apple","b":"banana"}
print(data)

# update(): Add / Update Elements In Dictionary 
data.update({"c":"cherry"}) # if key is not present, then add item 
print(data)

data.update({"a":"apricot"}) # if key is present, then update item 
print(data)

# pop(): Remove Item By Key 
data = {"a":"apple","b":"banana"}
print(data)
data.pop("a")
print(data)

# popitem(): Remove Last Item 
data = {"a":"apple","b":"banana"}
print(data)
data.popitem()
print(data)

# clear(): Empties Dictionary
data = {"a":"apple","b":"banana"}
print(data)
data.clear()
print(data)

# get(): Used To Get Value For Key
data = {"a":"apple","b":"banana"}
print(data)
print(data.get("a"))

# keys(): Used To get keys 
data = {"a":"apple","b":"banana"}
print(data)
print(data.keys())
for key in data.keys():
    print(key)
    
# values(): Used To get values 
data = {"a":"apple","b":"banana"}
print(data)
print(data.values())
for value in data.values():
    print(value)
    
# items(): Get Both Keys and Values
data = {"a":"apple","b":"banana"}
print(data)
print(data.items())
for item in data.items():
    print(item)
    
# setdefault(): returns a value of key, if key is already present 
# if key is not there, then add the item and return value
data = {"a":"apple","b":"banana"}
print(data)
print(data.setdefault("b","blueberry"))

data = {"a":"apple","b":"banana"}
print(data)
print(data.setdefault("c","cherry"))
print(data)

# copy(): Create Copy 
data = {"a":"apple","b":"banana"}
print(data)
backup = data.copy()
print(backup)