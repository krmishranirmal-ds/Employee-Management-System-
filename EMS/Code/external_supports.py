import os
import datetime

# To validate path
def read_records(record_file):
    with open(os.path.join(record_file),'r') as f:
        return f.readlines()                     #load all files in memory as list
                                                #enables search,edit,delete operations

def add_record(record_file,line):
    with open(os.path.join(record_file),'a') as f:          # no overwrite
        f.write(line + '\n')



# Validation of  email
def check_email(email):
    while True:
        if email.strip() == "":
            print("Email cannot be blank!!!!")
            email = input("Enter valid email : ")
            continue
        email = email.lower()
        if email.endswith("@gmail.com") or email.endswith("@hotmail.com") or email.endswith("@yahoo.com"):
            
            if "@" in email and email.count("@") == 1 and email.index("@") != 0:
                return email
        
        print("Invalid Email! Email should end with @gmail.com, @hotmail.com, or @yahoo.com.")
        email = input("Enter your email in correct format: ")  

# Validation of Name
def valid_name(name):
    parts = name.strip().split()

    if len(parts) == 0:
        return False

    for p in parts:
        if not p.isalpha():
            return False

    return True        

def check_password(password):
    special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/"

    while True:
        password = password.strip()

        if password == "":
            print("Password cannot be empty")

        elif len(password) < 6:
            print("Password must be at least 6 characters long")

        elif not any(c in special_chars for c in password):
            print("Password must contain at least one special character")

        elif not any(c.isupper() for c in password):
            print("Password must contain at least one uppercase letter")

        elif not any(c.islower() for c in password):
            print("Password must contain at least one lowercase letter")

        else:
            return password

        password = input("Enter Password: ")

# Validation of Age (20–50)
def valid_age(age):
    while True:
        if age.isdigit():
            age_int = int(age)
            if 20 <= age_int <= 50:
                return age_int

        print("Invalid Age! ")
        age = input("Enter Age: ")

# Validation of Address (alphabets only)
def valid_address(address):
    while True:
        if address.strip() == "":
            print("Address cannot be empty")
        else:
            parts = address.strip().split()
            valid = True

            for p in parts:
                if not p.isalpha():
                    valid = False
                    break

            if valid:
                return address

        print("Invalid Address! Only alphabets allowed")
        address = input("Enter Address: ")

# Validation of Salary (digits only)
def check_salary(salary):
    while True:
        salary = salary.strip()

        if salary.isdigit():
            return int(salary)

        print("Invalid Salary! Only digits allowed")
        salary = input("Enter Salary: ")

# Validation of ID
def check_id(user_id):
    while True:
        user_id = user_id.strip().upper()

        if len(user_id) == 3 and user_id[0] in ["E","M","B"] and user_id[1:].isdigit():
            return user_id

        print("Invalid ID! Format must be E01, M01, or B01")
        user_id = input("Enter ID: ")

# Validation of Degination
def check_designation(designation):

    valid_roles = [
        "Manager",
        "Accounting",
        "Sales",
        "Customer Support",
        "Developer",
        "Freshers",
        "Intern"

    ]

    while True:
        designation = designation.strip()
        if designation in valid_roles:
            return (designation)
        else:   
            print("Invalid Designation! Valid options!!")
            return None


#Validation of  Name
def check_name(name):
    while True:
        if name.isalpha():
            return name
        else:
            print("Please Enter Name in Correct Format !!!")


def edit_boss_profile2(boss_id):

    with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\boss.txt","r") as f:
        lines = f.readlines()

    new_lines = []

    for line in lines:
        data = line.strip().split(",")

        if len(data) < 4:
            new_lines.append(line)
            continue

        if data[1] == boss_id:

            print("Current Name:", data[0])
            print("Current Email:", data[2])

            new_name = input("Enter new name: ")
            if not valid_name(new_name):
                print("Invalid Name")
                return
            new_email = input("Enter new email: ")
            if not check_email(new_email):
                print("Invalid email")
                return

            updated = f"{new_name},{boss_id},{new_email}\n"
            new_lines.append(updated)

        else:
            new_lines.append(line)


    with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\boss.txt","w") as f:
        f.writelines(new_lines)

    print("Profile Updated Successfully")

def write_enquiry():
    enquiry=input("Write Enquiry \n")
    
    with open ("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\enquiry.txt","a") as f:
        f.write("\n"+enquiry + '\n')


def write_suggestion():
    suggestions=input("Give Suggestions  \n")      
    with open('C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\suggestions.txt','a') as f:
        f.write(suggestions + '\n')   


def view_emp_profile(emp_id):
    # emp_id=input("Employee ID : ")
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt")

    for record in records:#list returned by read_records
        data = record.strip().split(",")
        if data[1] == emp_id:
            print("----- Employee Profile -----")
            print("Name:", data[0])
            print("ID:", data[1])
            print("Designation:", data[2])
            print("Age:", data[3])
            print("Address:", data[4])
            print("Salary:", data[5])
            print("Email:", data[-2])
            return

    print("Employee not found")
    print("\n")
    print("\n")
    print("\n")
   


def view_manager_profile(manager_id):
    # manager_id=input("Enter manager id  ")

    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt")

    for record in records[1:]:
        data = record.strip().split(",")

        if data[1] == manager_id:

            name = data[0]
            manager_id = data[1]
            designation = data[2]
            age = data[3]
            address = data[4]
            salary = data[5] 
            email = data[6]

            print("----- Manager Profile -----")
            print("Name:", name)
            print("ID:", manager_id)
            print("Designation:", designation)
            print("Age:", age)
            print("Address:", address)
            print("Salary:", salary)
            print("Email:", email)

            return

    print("Manager not found")
    print("\n")


def view_enquiry():

    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\enquiry.txt")

    # Remove empty lines
    records = [line.strip() for line in records if line.strip()]

    if not records:
        print("No enquiries found")
        return

    print("----- Employee Enquiries -----")
    for enquiry in records:
        print(enquiry)
        print("----------------------------")
    print("\n")
      


def view_suggestion():
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\suggestions.txt")

    # Remove empty lines
    records = [line.strip() for line in records if line.strip()]        #gives usable list

    if not records:
        print("No suggestions found")
        return

    print("----- Employee Suggestions -----")

    for suggestion in records:
        print(suggestion)
        print("----------------------------")
    print("\n")



def view_all_employees():

    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt")

    if len(records) <= 1:
        print("No employee records found")
        return

    print("----- All Employees -----")

    for record in records[1:]:  # skip header
        data = record.strip().split(",")

      
        salary = data[5] 
        print("Name:", data[0])
        print("ID:", data[1])
        print("Designation:", data[2])
        print("Age:", data[3])
        print("Address:", data[4])
        print("Salary:", data[5])
        print("Email:", data[6])
        print("----------------------------")

    print("\n")


def delete_employee():
    emp_id=input("Enter employee ID  : ").strip()
    
    #read all lines from the file into a list 
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt")

    emp_email=input("Enter employee mail  : ").strip()
    
    #read all lines from the file into a list 
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt")

    if len(records) <= 1:
        # if only header exists file is empty
        print("No employee records found")
        return

    header = records[0]          # keep header
    new_records = [header]        # holds updated data and also non matching records
    deleted = False              # tracks if match was found

    #provides iteration over that list
    for record in records[1:]:  # skip header
        data = record.strip().split(",")   #split line into list 

        if data[1] == emp_id:
            deleted = True
            continue
        if data[6] == emp_email:
            deleted = True
            continue  # skip this record to delete
        new_records.append(record)# all non matching records into that list 

    if deleted:
        # completely overwrites existing file
        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt", "w") as f:
            for line in new_records:
                f.write(line if line.endswith("\n") else line + "\n")
                #  write updated records back to file
        print(f"Employee with ID {emp_id} has been deleted.")
    else:
        print("Employee not found.")      
    print("\n")


def add_employee():
    name = input("Enter Name: ").strip()
    if not valid_name(name):        
        return
    
    emp_id = input("Enter Employee ID: ").strip()
    if not  check_id(emp_id):
        return
    designation = input("Enter Designation: ").strip()
    if not check_designation(designation):
        return
    
    age = input("Enter Age: ").strip()
    if not valid_age(age):
        return
    address = input("Enter Address: ").strip()
    if not valid_address(address):
        return
    salary = input("Enter Salary : ").strip()
    if not check_salary(salary):
        return
    email = input("Enter Email: ").strip()
    if not check_email(email):
        return
    password = input("Enter Password: ").strip()
    if not check_password(password):
        return

    new_record = f"{name},{emp_id},{designation},{age},{address},{salary},{email},{password}\n"
    with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt", "a") as f:
        f.write(new_record)

    print(f"Employee {name} added successfully.")
    print("\n")




            
def edit_manager_profile(manager_id):
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt")

    if len(records) <= 1:
        print("No manager records found")
        return

    header = records[0]
    new_records = [header]
    edited = False

    for record in records[1:]:
        data = record.strip().split(",")

        if data[1] == manager_id:
            print("----- Edit Manager Profile -----")
            print("Press Enter to keep current value.")

            name = input(f"Name [{data[0]}]: ").strip() or data[0]
            if not valid_name(name):
                return
            designation = input(f"Designation [{data[2]}]: ").strip() or data[2]
            if not check_designation(designation):
                return
            
            age = input(f"Age [{data[3]}]: ").strip() or data[3]
            if not valid_age(age):
                return
            address = input(f"Address [{data[4]}]: ").strip() or data[4]
            if not valid_address(address):
                return
            salary = input(f"Salary [{data[5]}]: ").strip() 
            if not check_salary(salary):
                return
            email = input(f"Email [{data[6]}]: ").strip() or data[6]
            if not check_email(email):
                print("Invalid email")
                return
            password = input(f"Password [hidden]: ").strip() or data[-1]
            if not check_password(password):
                return

   

            new_record = f"{name},{manager_id},{designation},{age},{address},{salary},{email},{password}\n"
            new_records.append(new_record)
            edited = True
        else:
            new_records.append(record if record.endswith("\n") else record + "\n")  #add the record in new line 

    if edited:
        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt", "w") as f:
            f.writelines(new_records)
        print("Manager profile updated successfully.")
    else:
        print("Manager not found.")            


            
def edit_employee_profile():
    employee_id=input("Enter employee ID  ")
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt")

    if len(records) <= 1:
        print("No employee records found")
        return

    header = records[0]
    new_records = [header]
    edited = False

    for record in records[1:]:
        data = record.strip().split(",")

        if data[1] == employee_id:
            print("----- Edit Employee Profile -----")
            print("Press Enter to keep current value.")

            name = input(f"Name [{data[0]}]: ").strip() or data[0]
            if not valid_name(name):
                return
            designation = input(f"Designation [{data[2]}]: ").strip() or data[2]
            if not check_designation(designation):
                return
            
            age = input(f"Age [{data[3]}]: ").strip() or data[3]
            if not valid_age(age):
                return
            address = input(f"Address [{data[4]}]: ").strip() or data[4]
            if not valid_address(address):
                return
            salary = input(f"Salary [{data[5]}]: ").strip() 
            if not check_salary(salary):
                return
            email = input(f"Email [{data[6]}]: ").strip() or data[6]
            if not check_email(email):
                print("Invalid email")
                return
            password = input(f"Password [hidden]: ").strip() or data[-1]
            if not check_password(password):
                return

   

            new_record = f"{name},{employee_id},{designation},{age},{address},{salary},{email},{password}\n"
            new_records.append(new_record)
            edited = True
        else:
            new_records.append(record if record.endswith("\n") else record + "\n")

    if edited:
        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt", "w") as f:
            f.writelines(new_records)
        print("Employee profile updated successfully.")
    else:
        print("Employee not found.") 
               


def add_manager():
    name = input("Enter Name: ").strip()
    if not valid_name(name):
        
        return
    manager_id = input("Enter Manager ID: ").strip()
    if not check_id(manager_id):
        return
    designation = input("Enter Designation: ").strip()
    if not check_designation(designation):
        return
    age = input("Enter Age: ").strip()
    if not valid_age(age):
        return
    address = input("Enter Address: ").strip()
    if not valid_address(address):
        return
    salary = input("Enter Salary : ").strip()
    if not check_salary(salary):
        return
    email = input("Enter Email: ").strip()
    if not check_email(email):
                return
    password = input("Enter Password: ").strip()
    if  not check_password(password):
        return
    new_record = f"{name},{manager_id},{designation},{age},{address},{salary},{email},{password}\n"

    with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt", "a") as f:
        f.write(new_record)
    print(f"Manager {name} added successfully.")
    print("\n")


def delete_manager():
    manager_id=input("Enter Manager ID:   ").strip()
    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt")

    # If no records found
    if len(records) <= 1:
        print("No Manager records found")
        return

    header = records[0]  # keep header
    new_records = [header]
    deleted = False

    for record in records[1:]:
        if not record.strip():#skip empty lines
            continue
        data =[ field.strip() for field in record.split(",")]


        if data[1] == manager_id:
            deleted = True
            continue 
         # skip this record to delete
        new_records.append(record if record.endswith("\n") else record + "\n")

    if deleted:
        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt", "w") as f:
            f.writelines(new_records)
        print(f"Manager with ID {manager_id} has been deleted.")
    else:
        print("Manager not found.")    
        print("\n")
        print("\n")
        print("\n")
       


def view_all_managers():

    records = read_records("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt")

    if len(records) <= 1:
        print("No manager records found")
        return

    print("----- All Managers -----")

    for record in records[1:]:  # skip header
        data = record.strip().split(",")

        # Handle salary with comma
        salary = data[5] 

        print("Name:", data[0])
        print("ID:", data[1])
        print("Designation:", data[2])
        print("Age:", data[3])
        print("Address:", data[4])
        print("Salary:", data[5])
        print("Email:", data[6])
        print("----------------------------")
        print("\n")
        print("\n")
        print("\n")

def search_user( ):
    user_type=input("Post [Employee or Manager]: ").lower()
    search_value=input("value to search by (ID, Name, or Email)")

    filename = "C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt" if user_type == "employee" else "C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt"
    records = read_records(filename)

    for record in records[1:]:  # skip header
        data = record.strip().split(",")

        if search_value == data[0] or search_value == data[1] or search_value == data[-2]:
            print(f"{user_type.capitalize()} found:")
            print(record.strip())
            return

    print(f"{user_type.capitalize()} not found.")

def delete_user():
    user_type=input("Post [Employee or Manager]: ").lower()
    search_value=input("Value to delete by (ID, Name, or Email)")

    filename = "C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt" if user_type == "employee" else "C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt"
    records = read_records(filename)


    if len(records) <= 1:
        print(f"No {user_type} records found")
        return

    header = records[0]
    new_records = [header]
    deleted = False

    for record in records[1:]:
        data = record.strip().split(",")

        if search_value == data[0] or search_value == data[1] or search_value == data[-2]:
            deleted = True
            continue  # skip this record to delete
        new_records.append(record if record.endswith("\n") else record + "\n")

    if deleted:
        with open(filename, "w") as f:
            f.writelines(new_records)
        print(f"{user_type.capitalize()} with value '{search_value}' has been deleted.")
    else:
        print(f"{user_type.capitalize()} not found.")












