# Dictionaries 

# empty dictionary 
empty_dict = {}
print(empty_dict)
print(type(empty_dict))

empty_dict = dict()
print(empty_dict)
print(type(empty_dict))

# Dict With Numeric Data 
data = {1:10,2:20,3:30,4:40,5:50}
print(data)

# Dict With Text Data 
data = {"c1":"python","c2":"ai","c3":"cloud"}
print(data)

# Dict With Mixed Data 
data = {1:10,2:20,3:30,"c1":"python","c2":"ai","gpa":5.5,"passed":True,"aadhar":None}
print(data)


# Accessing Data In Dict
data = {1:10,2:20,3:30,4:40,5:50}
print(data)

# first element 
# first_element = data[0] # KeyError: 0
first_element = data[1] # here 1 is key not index
print(first_element)

# last element 
last_element = data[5]
print(last_element)

# last_element = data[10] # KeyError: 
# print(last_element)

# Access Individual Elements 
data = {1:10,2:20,3:30,4:40,5:50}
print(data)

print(data)
print(data[1])
print(data[2])
print(data[3])
print(data[4])
print(data[5])

print("=============")

# Access Individual Elements -> 10k elements 
data = {1:10,2:20,3:30,4:40,5:50,1000:100000}
for num in data: # Only Keys We Got 
    print(num)

print("=============")

data = {1:10,2:20,3:30,4:40,5:50,1000:100000}
for key in data: # Only Keys We Got 
    print(data[key]) 
    
    
# Apply Operators -> Multiply Each Element with 10 
data = {1:10,2:20,3:30,4:40,5:50,1000:100000}
for num in data:
    print(data[num] * 10)

    
data = {"c1":"python","c2":"ai","c3":"cloud"}
print(data)
# print(data.upper())
for course in data:
    print(data[course].upper())
    
# Apply Conditionals -> Give Only Even Numbers
data = {1:10,2:20,3:35,4:40,5:55}
for num in data:
    if data[num] % 2 == 0:
        print(data[num])

# Duplicates Allowed - Values        
data = {1:10,2:20,3:25,4:10,5:20}
print(data)

data = {1:10,2:20,1:30,4:40,5:50}
print(data)

# Keys Must Be Immutable Objects Only
# data = {['ten']:10,['twenty']:20} # TypeError: unhashable type: 'list'
# print(data)

data = {('ten'):10,('twenty'):20} # TypeError: unhashable type: 'list'
print(data)

data = {"c1":"python","c2":"ai","c3":"cloud"}
print(data)

# Real World Dictionaries
# https://media.licdn.com/dms/image/v2/D4D12AQGwOUMYbhUu-A/article-cover_image-shrink_720_1280/article-cover_image-shrink_720_1280/0/1682148646113?e=2147483647&v=beta&t=qeCSY5Ktzx2jkeq7suYaSBV_-OS_18P-yuabrIhNWcU
# https://www.anbowell.com/_astro/guide_to_json.DimYsN86.webp
# https://www.goanywhere.com/sites/default/files/styles/max_2600x2600/public/2022-08/example_json_file_0.png.webp?itok=nS3qt8dd

# Students Data We Want To Store
students = {"101":{}, "102":{}, "103":{}}

students = {
    "101": {
        "name": "Ravi",
        "email": "ravi@gmail.com",
        "courses": ["python","ai","devops"],
        "courses_fee": (10000,25000,20000)
    },
    "102": {
        "name": "John",
        "email": "john@gmail.com",
        "courses": ["java","spring","sql"],
        "courses_fee": (10000,25000,20000)
    }
}

print(type(students))
print(students)

# Dictionary Operations / Methods
print(dir(data))