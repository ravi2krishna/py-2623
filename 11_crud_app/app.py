# Student Management System

# Build Menu Based System -> In Future, once you learn Frontend, you can create buttons 

# System Info -> READ ONLY (Tuple)
SYSTEM_INFO = ("Digital Tech","Student Management System","v1")

# Admin Info -> READ ONLY (Tuple)
ADMIN_INFO = ("9999999999","admin@digital.com")

# Display System Info
print("=" * 50)
print(f"        Welcome To {SYSTEM_INFO[0]}")
print(f"        {SYSTEM_INFO[1]}")
print(f"        Application Version: {SYSTEM_INFO[-1]}")
print("=" * 50)

# Core Functionalities (CRUD)
# Add Student -> ID, Name, Scores, Skills
# Represent Students In Dictionary

# students = {
#     "101": {
#         "name": "Ravi",
#         "scores": [90,90,80],
#         "skills": {"python","ai","sql"}
#     },
#     "102": {
#         "name": "John",
#         "scores": [90,80],
#         "skills": {"java","sql"}
#     }
# }

students = {}

# Build Menu Based System For Different CRUD Operations 

while True:
    # Assume These Are Like Buttons 
    print("1 - Create Student")
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Exit Application")
    
    choice = input("Enter Your Choice (1-5): ")
    
    if choice == "1":
        # Create Student
        print("=" * 30)
        print("     Creating Student")
        print("=" * 30)
        
        student_id = input("Enter ID: ")
        
        if student_id in students:
            print(f"OOPS!!!! Student ID {student_id} Already Exists In System")
        else:
            name = input("Enter Name: ").title() 
            scores = []
            while True:
                score_input = input("Enter Score or Type done: ")
                if score_input == "done":
                    break 
                score_input = int(score_input)
                if 0 <= score_input <= 100:
                    scores.append(score_input)
                else:
                    print(f"Invalid Score Given {score_input}, Should Be Only (0-100)")
            
            skills = set()
            while True:
                skill_input = input("Enter Skill or Type done: ")
                if skill_input == "done":
                    break 
                else:
                    skills.add(skill_input)
            
            print(students) # Before Adding 
            
            print("======== Adding Student ========")
            
            students[student_id] = {
                "name": name,
                "scores": scores,
                "skills": skills
            }
            
            print(students) # After Adding 
        
    elif choice == "2":
        # Update Student
        print("=" * 30)
        print("     Updating Student")
        print("=" * 30)
    
    elif choice == "3":
        # Delete Student
        print("=" * 30)
        print("     Deleting Student")
        print("=" * 30)

    elif choice == "4":
        # Read Student
        print("=" * 30)
        print("     Reading Student")
        print("=" * 30)
    
    elif choice == "5":
        # Exit Application
        print("=" * 30)
        print("     Exiting Application")
        print("=" * 30)
        break
    
    else:
        # Invalid Choice
        print("=" * 50)
        print("     Invalid Option Selected, Use Only (1-5)")
        print("=" * 50)
