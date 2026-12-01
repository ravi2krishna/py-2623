# String Methods / Operations

name = "ravi"
print(name)

# capitalize(): Return a copy of the string with its first character capitalized and the rest lowercased.
# Manipulations
name = "ravi"
print(name)
result = name.capitalize()
print(result)

# Manipulations - Transformations - Validations

# Simulate Gmail Functionality - Transformation
#        RAVi2KriSHnA -> ravi2krishna@gmail.com 

email = input("Enter Email ID: ")
print("Original Email: " +email)
# lower(): To convert a string to lowercase in Python, use the built-in
transformed_email = email.lower()
print("Transformed Email: " +transformed_email)

# strip(): Removes Spaces From Both Ends 
# lstrip(): Removes Spaces From Left Side
# rstrip(): Removes Spaces From Right Side
transformed_email = transformed_email.strip()
print("Transformed Email: " +transformed_email)

# add domain @gmail.com, Use concatenation
domain = "@gmail.com"
transformed_email = transformed_email+domain
print("Transformed Email: " +transformed_email)

print("=" * 50)

# Simulate PAN CARD Functionality - Validations & Transformation
# https://www.pan.utiitsl.com/
pan = input("Enter PAN ID: ")
print("Original PAN: "+pan) # @anomp9912w --> anomp9912w --> an99

# isalnum: To check if a string contains only letters and numbers in Python, use the built-in str.isalnum() method. It returns True if every character in the string is alphanumeric and the string is not empty; otherwise, it returns False
valid_pan = pan.isalnum()
print(f"Given PAN {pan} is {valid_pan}")

valid_pan = pan.isalnum() and len(pan) == 10
print(f"Given PAN {pan} is {valid_pan}")

# asdfg12345 -> Invalid

print("=" * 50)

# ABCPR1234A (5 should be alphabets - 4 should be numbers - last should be alphabet)


pan = input("Enter PAN ID: ")
print("Original PAN: "+pan) # @anomp9912w --> anomp9912w --> an99

if len(pan) == 10:
    first_five = pan[0:5:1]
    middle_four = pan[5:9:1]
    last_one = pan[-1]
    
    # isalpha(): To check if a string contains only letters 
    # isdigit(): To check if a string contains only Numbers 
    # upper(): To convert a string to uppercase in Python, use the built-in 
    if first_five.isalpha() and middle_four.isdigit() and last_one.isalpha():
        transformed_pan = pan.upper()
        print(f"Transformed PAN: {transformed_pan}")
    else:
        print(f"Given {pan} Is Invalid")
else:
    print("PAN Should Be 10 Characters Exactly")
    
    
print("=" * 50)

# Try Aadhar Validation - GST Validations 
