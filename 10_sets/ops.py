# Set Operations 

# add(): Add element to set 
data = {10,20,30,40,50}
print(data)

data.add(60)
print(data)

# update(): Add Multiple elements to set 
data = {10,20,30,40,50}
print(data)
data.update([60,70,80,80,60])
print(data)

# pop(): Remove Random Element 
data = {10,20,30,40,50}
print(data)
data.pop()
print(data)

# remove(): Remove By Value
data = {10,20,30,40,50}
print(data)
data.remove(30)
print(data)
# data.remove(300) # KeyError: 300
print(data)

# discard(): Remove By Value, No error if value not found
data = {10,20,30,40,50}
print(data)
data.discard(20)
print(data)
data.discard(300) 
print(data)

# clear(): Empties Set 
data = {10,20,30,40,50}
print(data)
data.clear()
print(data)

# copy(): Copies Set
data = {10,20,30,40,50}
print(data)
backup = data.copy()
print(backup)

# Methods Specific To Sets Only 
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

# union(): Combine Sets
print(s1.union(s2))

# intersection(): Get Common Elements From Set 
print(s1.intersection(s2))

print(s1)
print(s2)

# intersection_update(): Get Common Elements From Set, updates calling set  
print(s1.intersection_update(s2))

print(s1)
print(s2)

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

# difference(): Remove Common Elements and give unique elements
print(s1.difference(s2))
print(s2.difference(s1))

print(s1)
print(s2)

# difference_update(): Remove Common Elements and give unique elements, updates calling set  
print(s1.difference_update(s2))

print(s1)
print(s2)

# symmetric_difference(): Remove Common Elements From Sets and takes combined elements from both sets 
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

print(s1.symmetric_difference(s2))

print(s1)
print(s2)


# symmetric_difference_update(): Remove Common Elements From Sets and takes combined elements from both sets, Updates Calling Set 

print(s1.symmetric_difference_update(s2))

print(s1)
print(s2)

# issubset(): checks if given set is subset of another set 
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}

print(s2.issubset(s1))
print(s3.issubset(s1))

# issuperset(): checks if given set is superset of another set 
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}

print(s1.issuperset(s2))
print(s1.issuperset(s3))

# isdisjoint(): Checks if sets have no common elements 
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}

print(s1.isdisjoint(s2))
print(s1.isdisjoint(s3))