from datetime import datetime
from external_supports import write_enquiry
from external_supports import write_suggestion
from external_supports import view_emp_profile
from external_supports import edit_employee_profile


def Employee():
    attempts = 0
    while attempts < 3:

        emp_id = input("Enter Employee ID :   ")
        emp_password = input("Enter your respective Password :   ")

        login_success = False

        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\employee_records.txt","r") as f:
            lines = f.readlines()

        for line in lines[1:]:      # for skipping header
            data = line.strip().split(",")

            if data[1].strip() == emp_id and data[-1].strip() == emp_password:
                login_success = True
                break


        if login_success:
            

            with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\Login_records.txt", "a") as log:
                login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                log.write(f"{emp_id},{login_time}\n")
            

            print("Logged In Successfully")

            while True:

                print("1. Profile")
                print("2. Write Enquiry")
                print("3. Write Suggestions")
                print("4. Edit profile")
                print("5. Logout")
                print()

                choose = int(input("Choose any of the above options :   "))

                if choose == 1:
                    view_emp_profile(emp_id)

                elif choose == 2:
                    write_enquiry()

                elif choose == 3:
                    write_suggestion()

                elif choose == 4:
                    edit_employee_profile()

                elif choose == 5:
                    print("Logged Out Successfully!!!")
                    break

            return

        else:
            print("You may have entered wrong ID or password!!! Try Again!!!")
            attempts += 1
            print(f"{3-attempts} attempts left!!!Be sure")

    print("Too many attempts")


if __name__ == "__main__":
    Employee()


 
