# Functional Programming 

# Without Functions 

# User One Wants To Calculate Arithmetic Operations For Below Values 
num1 = 10
num2 = 5

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 20)

# Another User Two Wants To Calculate Arithmetic Operations For Below Values 
num1 = 20
num2 = 5

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 20)

# Another User Three Wants To Calculate Arithmetic Operations For Below Values 
num1 = 200
num2 = 50

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 50)

# With Functions 
def math_ops():
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
# User One Wants To Calculate Arithmetic Operations For Below Values 
num1 = 10
num2 = 5
math_ops()
print("=" * 20)
# Another User Two Wants To Calculate Arithmetic Operations For Below Values 
num1 = 20
num2 = 5
math_ops()
print("=" * 20)
# Another User Three Wants To Calculate Arithmetic Operations For Below Values 
num1 = 200
num2 = 50
math_ops()
print("=" * 50)

# math_ops(10,5) # TypeError: math_ops() takes 0 positional arguments but 2 were given

# With Functions & Parameters
def math_ops(num1,num2): # num1,num2 are Parameters
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
# math_ops() # TypeError: math_ops() missing 2 required positional arguments: 'num1' and 'num2'
math_ops(10,5)
print("=" * 20)
math_ops(20,5)
print("=" * 20)
math_ops(200,50)
print("=" * 20)

# processes data 
def process_email(email_id):
    print(email_id.lower()+"gmail.com")
    
process_email("RaVI")   

print("=" * 20)

# Positional Arguments
def employee_info(emp_name,emp_email,emp_location):
    print(f"Hi {emp_name} your email is {emp_email} and work location is {emp_location}")
    
employee_info("Hyderabad","Ravi","ravi@gmail.com")

print("=" * 50)

employee_info("John","john@gmail.com","Pune")

print("=" * 50)

# Keyword Arguments
def employee_info(emp_name,emp_email,emp_location):
    print(f"Hi {emp_name} your email is {emp_email} and work location is {emp_location}")
    
employee_info("Hyderabad","Ravi","ravi@gmail.com")

print("=" * 50)

employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com")

print("=" * 50)

# Without Default Arguments
def employee_info(emp_name,emp_email,emp_location,org_name):
    print(f"Hi {emp_name} your email is {emp_email} and working for {org_name} at location {emp_location}")
    
employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com",org_name="IBM")

print("=" * 50)

employee_info(emp_location="Pune",emp_name="John",emp_email="john@gmail.com",org_name="IBM")

print("=" * 50)

employee_info(emp_location="Bangalore",emp_name="Mike",emp_email="mike@gmail.com",org_name="IBM")

print("=" * 50)

# With Default Arguments
def employee_info(emp_name,emp_email,emp_location,org_name="IBM"):
    print(f"Hi {emp_name} your email is {emp_email} and working for {org_name} at location {emp_location}")
    
employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com")

print("=" * 50)

employee_info(emp_location="Pune",emp_name="John",emp_email="john@gmail.com")

print("=" * 50)

employee_info(emp_location="Bangalore",emp_name="Mike",emp_email="mike@gmail.com")

print("=" * 50)

employee_info(emp_location="Pune",emp_name="John",emp_email="john@gmail.com",org_name="TCS")

print("=" * 50)

# Without Arbitrary Positional Arguments
def add_numbers_one(n1):
    print(n1)
    
def add_numbers_two(n1,n2):
    print(n1+n2)

def add_numbers_three(n1,n2,n3):
    print(n1+n2+n3)
    
add_numbers_one(10)
add_numbers_two(10,20)
add_numbers_three(10,20,30)

# add_numbers_five(10,20,30,40,50)
# add_numbers_ten(10,20,30,40,50,.....,100)

print("=" * 50)

# With Arbitrary Positional Arguments
def add_numbers(*numbers):
    print(numbers) 

add_numbers(10,20)
add_numbers(10,20,30)
add_numbers(10,20,30,40,50,60,70,80,90,100)

print("=" * 50)

def add_numbers(*numbers):
    total_sum = 0
    for num in numbers:
        total_sum += num
    print(f"Total Sum Is {total_sum}")

add_numbers(10,20)
add_numbers(10,20,30)
add_numbers(10,20,30,40,50,60,70,80,90,100)

def profile(*info):
    print(info)
    
profile("ravi")
profile("ravi","krishna")

print("=" * 50)

# Arbitrary Keyword Arguments
def profile(**info):
    print(info)
    
profile(first_name="Ravi")
print("=" * 50)

profile(first_name="Ravi",last_name="Krishna",email="ravi@gmail.com")
print("=" * 50)

# Without return 
def add(a,b):
    a + b 
    
add(10,20)

print(add(10,20))

# With return
def add(a,b):
   return a + b 
    
add(10,20)

print(add(10,20))

# # Problem Statement 
# def add(a,b):
#     print(a+b)
    
# # Function Composition
# def sub(c,d,e): # add c & d then minus e => c + d - e
#     print(add(c,d) - e) # None - 5

# sub(3,4,5) # 7 - 5 = 2 # TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'

# Problem Solution 
def add(a,b):
    return a+b
    
# Function Composition
def sub(c,d,e): # add c & d then minus e => c + d - e
    print(add(c,d) - e) # 7 - 5

sub(3,4,5)

print("=" * 50)

# If you use return, make sure it's the last part of statement to be executed
def add(a,b):
    print("Calculation Started")
    return a + b
    print("Calculation Completed") # Code is structurally unreachable

print(add(10,20))

print("=" * 20)

# Without Lambda Functions 
def add(a,b):
    return a + b 
print(add(10,20))

# With Lambda Functions 
# lambda arguments:expression
lambda a,b:a + b
# print((lambda_function)(arguments)) # IILE

print((lambda a,b:a + b)(100,200))

# Without Lambda 
def is_even_num(num):
    if num % 2 == 0:
        return True 
    else:
        return False 
        
print(is_even_num(11))
print(is_even_num(10))

# With Lambda Functions 
# lambda arguments:expression
lambda num:num % 2 == 0
# print((lambda_function)(arguments)) # IILE

print((lambda num:num % 2 == 0)(12))
print((lambda num:num % 2 == 0)(13))

# Write a script/program to take a list of numbers and 
# return the square of list of numbers
# [1,2,3,4,5]   ==>    [1,4,9,16,25]
def square_list(numbers):
    squared_list = []
    for num in numbers:
        squared_list.append(num * num)
    return squared_list
print(square_list([1,2,3,4,5]))
        
# With Higher Order Function map()
# Write a script/program to take a list of numbers and 
# return the square of list of numbers
# [1,2,3,4,5]   ==>    [1,4,9,16,25]
# map(function,Iterable) 
map((lambda num:num * num),[1,2,3,4,5]) 
print(map((lambda num:num * num),[1,2,3,4,5]))
print(list(map((lambda num:num * num),[1,2,3,4,5]))) # One Liner 


# Write a script/program to take a list of numbers and return the even list of numbers 
# [1,2,3,4,5,6,7,8,9,10]    ==>     [2,4,6,8,10]
def even_list(numbers):
    evened_list = []
    for num in numbers:
        if num % 2 == 0:
            evened_list.append(num)
    return evened_list
print(even_list([1,2,3,4,5,6,7,8,9,10]))

# With Higher Order Function filter()
# Write a script/program to take a list of numbers and return the even list of numbers 
# [1,2,3,4,5,6,7,8,9,10]    ==>     [2,4,6,8,10]
# filter(function,Iterable)
filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10])
print(filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10]))
print(list(filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10])))
