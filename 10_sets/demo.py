# Sets 

# empty set 
empty_set = {} # This is dictionary, empty set cannot be created with {}
print(empty_set)
print(type(empty_set))

empty_set = set()
print(empty_set)
print(type(empty_set))

# Set With Numeric Data 
data = {10,20,30,40,50}
print(data)

# Set With Text Data 
data = {"python","ai","cloud"}
print(data)

# Set With Mixed Data 
data = {10,20,30,"python","ai","cloud",5.5,True,None}
print(data)

# Accessing Data In Sets 
# data = {10,20,30,40,50}
# print(data)

# # first element 
# first_element = data[0]
# print(first_element)

# # last element 
# last_element = data[-1]
# print(last_element)

# Access Individual Elements -> 10k elements 
data = {10,20,30,40,50,10000}
for num in data:
    print(num)
    
# Apply Operators -> Multiply Each Element with 10 
data = {10,20,30,40,50,10000}
for num in data:
    print(num * 10)

data = {"python","ai","cloud"}
print(data)
# print(data.upper())
for course in data:
    print(course.upper())
    
# Apply Conditionals -> Give Only Even Numbers
data = {10,20,35,40,55}
for num in data:
    if num % 2 == 0:
        print(num)

# Duplicates Allowed In Lists & Order Is Preserved
data = {10,20,35,40,55,10,20,10,20}
print(data)


# Set Operations / Methods
print(dir(data))