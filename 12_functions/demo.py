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