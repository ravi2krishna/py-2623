# Tuples 

# empty tuple 
empty_tuple = ()
print(empty_tuple)
print(type(empty_tuple))

empty_tuple = tuple()
print(empty_tuple)
print(type(empty_tuple))

# Tuple With Numeric Data 
data = (10,20,30,40,50)
print(data)

# Tuple With Text Data 
data = ("python","ai","cloud")
print(data)

# Tuple With Mixed Data 
data = (10,20,30,"python","ai","cloud",5.5,True,None)
print(data)

# Accessing Data In Tuples
data = (10,20,30,40,50)
print(data)

# first element 
first_element = data[0]
print(first_element)

# last element 
last_element = data[-1]
print(last_element)

# last element 
# last_element = data[10] # IndexError: tuple index out of range
# print(last_element)

# Slicing Is Same As Strings, In Tuples Too 
data = (10,20,30,40,50)
print(data)
print(data[1:3:1]) # 20, 30

# Access Individual Elements 
data = (10,20,30,40,50)
print(data)
print(data[0])
print(data[1])
print(data[2])
# print(data[n])

# Access Individual Elements -> 10k elements 
data = (10,20,30,40,50,10000)
for num in data:
    print(num)
    

# Apply Operators -> Multiply Each Element with 10 
data = (10,20,30,40,50,10000)
for num in data:
    print(num * 10)
    
data = ("python","ai","cloud")
print(data)
# print(data.upper())
for course in data:
    print(course.upper())
    
# Apply Conditionals -> Give Only Even Numbers
data = (10,20,35,40,55) 
for num in data:
    if num % 2 == 0:
        print(num)
        
# Duplicates Allowed In Lists & Order Is Preserved
data = (10,20,35,40,55,10,20,10,20)
print(data)

# Tuple Operations / Methods
print(dir(data))