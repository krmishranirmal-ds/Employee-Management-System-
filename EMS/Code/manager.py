
from external_supports import view_enquiry
from external_supports import view_suggestion
from external_supports import view_emp_profile
from external_supports import view_all_employees
from external_supports import delete_employee
from external_supports import add_employee
from external_supports import edit_manager_profile
from external_supports import view_manager_profile
from datetime import datetime

def Manager():
    print("Manager Function Mode On")
    attempts = 0

    while attempts < 3:

        manager_id = input("ID: ")
        manager_password = input("Password: ")

        login_success = False

        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\manager_records.txt","r") as f:
            lines = f.readlines()

        for line in lines[1:]:  # skip header
            data = line.strip().split(",")
    
            # TO PREVENT INDEX ERROR
            if len(data) < 8:
                continue

            if manager_id == data[1].strip() and manager_password == data[-1].strip():
                login_success = True
                break

        if login_success:
            with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\Login_records.txt", "a") as log:
                login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                log.write(f"{manager_id},{login_time}\n")

            print("Logged In Successfully")

            while True:

                print("\n1. View Profile")
                print("2. Edit Profile")
                print("3. Search Employee")
                print("4. View Employees")
                print("5. Delete Employee")
                print("6. Add Employee")
                print("7. View Enquiry")
                print("8. View Suggestions")
                print("9. Logout")
                print()

                select = int(input("Choose option: "))

                if select == 1:
                    view_manager_profile(manager_id)

                elif select == 2:
                    edit_manager_profile(manager_id)

                elif select == 3:
                    emp_id = input("Employee ID: ")
                    view_emp_profile(emp_id)

                elif select == 4:
                    view_all_employees()

                elif select == 5:
                    delete_employee()

                elif select == 6:
                    add_employee()

                elif select == 7:
                    view_enquiry()

                elif select == 8:
                    view_suggestion()

                elif select == 9:
                    print("Logged Out Successfully!!!")
                    break

                else:
                    print("Invalid Input.Try again!!!")

            return  # exit after logout

        else:
            print("Invalid ID/Password!!!Try Again!!!")
            attempts += 1

    print("Too many attempts")
    print(f"{3 - attempts} attempts remaining.")        #only 3 attempts are allowed


if __name__ == "__main__":
    Manager()