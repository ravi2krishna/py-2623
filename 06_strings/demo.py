# Strings In Python 

# Single Line Strings 
s1 = 'hello' # Recommended
print(s1)
print(type(s1))

s2 = "hello" # Recommended
print(s2)
print(type(s2))

s3 = """hello""" # Not Recommended
print(s3)
print(type(s3))

s4 = '''hello''' # Not Recommended
print(s4)
print(type(s4))

# Multi Line Strings
# define_python = 'Python is a high-level, general-purpose programming language. 
#         It emphasizes code readability, simplicity, and ease-of-writing 
#         with the use of significant indentation, "plain English" naming, 
#         an extensive ("batteries-included") standard library, and garbage collection.'

# print(define_python)

define_python = '''Python is a high-level, general-purpose programming language. 
        It emphasizes code readability, simplicity, and ease-of-writing 
        with the use of significant indentation, "plain English" naming, 
        an extensive ("batteries-included") standard library, and garbage collection.'''

print(define_python)


define_python = """Python is a high-level, general-purpose programming language. 
        It emphasizes code readability, simplicity, and ease-of-writing 
        with the use of significant indentation, "plain English" naming, 
        an extensive ("batteries-included") standard library, and garbage collection"""

print(define_python)

# When you use single quote in a string, enclose them in double quotes 
question = "How Are You ?"
# answer = 'i'm fine' 
answer = "i'm fine"
print(answer)

# When you use double quote in a string, enclose them in single quotes 
question = "How Are You ?"
# answer = "i"m fine"
answer = 'i"m fine'
print(answer)

# When you use both single quote and double quote in a string, enclose them in triple single / double quotes 
question = "How Are You ?"
answer = '''i"m fine i'm fine'''
print(answer)

# Indexing 
text = "python"
print(text)

# Access Character In String

# Positive Indexing
print(text[0])
print(text[1])

# Negative Indexing
print(text[-1])
print(text[-2])

# print(text[10]) # IndexError: string index out of range

print("========")

# Print All Individual Characters
text = "python"
for character in text:
    print(character)

print("========")
    
print("Length Of String: ",len(text))

print("========")

# Slicing
text = "python"
print(text)

            # 0   1 2  3  4  5
            # p   y t  h  o  n
            # -6 -5 -4 -3 -2 -1    

print(text[0:3:1]) # pyt 
print(text[::]) # python
print(text[1:3]) # yt 
print(text[0:5:2]) # pto 
print(text[0:20:2]) # pto 

print(text[-4:-1:1]) # tho 
print(text[-4:-1:-1]) # empty 
print(text[-4::-1]) # typ 
print(text[-4:-6:-1]) # ty / empty  


# String Concatenation
s1 = "python "
s2 = "language"
print(s1+s2)

# Formatted String Literals (f-strings)
age = 30
# print("My Age Is: "+age) # TypeError: can only concatenate str (not "int") to str
print(f"My Age Is {age} ")

# String Repetition 
laugh="HaHa"
print(laugh)

hard_laugh = laugh * 5
print(hard_laugh)

# String Immutability 
name = "ravi"
print(name)

# Requirement is Ravi 
print(name[0]) 
# name[0] = 'R' # TypeError: 'str' object does not support item assignment
print(name)

# Just For Understanding List Is An Mutable Object (Means Can Be Changed)
name = ["r","a","v","i"]
print(name)
print(name[0])
name[0] = 'R'
print(name)
