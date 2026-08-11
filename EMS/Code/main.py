from manager import Manager
from boss import Boss
from employee import  Employee
import sys
def merge():
    print()
    print("WELCOME_TO_EMPLOYEE_MANAGEMENT_SYSTEM".center(40,"-"))
    print("-"*40)
    print("-----------------------------------")
    print("            Group Details    ")
    print("-----------------------------------")
    print("Nirmal_Kumar_Mishra_NP071521")
    print("Sirish_Shrestha_NP071563")
    print("Sunil_Adhikari_NP071575")
    print("Sakshyam_Niraula_NP071482")
    print("-----------------------------------")
    print()

    print("1. Boss")
    print("2. Manager")
    print("3. Employee")
    print("4. EXIT!!!")
    print()
    role=input("Enter any of the Above : ")

    if role == "1":     
        Boss()

    elif role == "2":
        Manager()

    elif role == "3":
        Employee()
    elif role == "4":
        sys.exit()
        
    else:
        print("Invalid Input")    
    
merge()

