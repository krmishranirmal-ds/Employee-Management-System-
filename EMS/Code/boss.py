from external_supports import add_manager
from external_supports import delete_manager
from external_supports import view_all_employees
from external_supports import view_all_managers
from external_supports import search_user
from external_supports import delete_user
from external_supports import add_employee
from external_supports import edit_boss_profile2

from datetime import datetime

def Boss():
    print("Boss Function Mode On")
    attempts = 0

    while attempts < 3:

       
        boss_id = input("Enter your respective ID :   ")
        boss_password=input("Enter your respective Password :   ")

        login_success = False

        with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\boss.txt","r") as f:
            lines = f.readlines()

        for line in lines[1:]:
            data = line.strip().split(",")

            if data[1] == boss_id and data[-1] == boss_password:
                login_success = True
                break


        if login_success:
            with open("C:\\Users\\krmis\\OneDrive\\Desktop\\Gautam\\main.py\\Py assignment\\text files\\Login_records.txt", "a") as log:
                login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                log.write(f"{boss_id},{login_time}\n")

            print("Logged In Successfully")

            while True:

                print("1. Edit Profile")
                print("2. Add Manager")
                print("3. Remove Manager")
                print("4. View Employee")
                print("5. View Manager")
                print("6. Search User")
                print("7. Delete User")
                print("8. Logout")
                print()

                select = int(input("Select any of the above options :   "))

                if select == 1:
                    edit_boss_profile2(boss_id)

                elif select == 2:
                    add_manager()

                elif select == 3:
                    delete_manager()

                elif select == 4:
                    view_all_employees()

                elif select == 5:
                    view_all_managers()

                elif select == 6:
                    search_user()

                elif select == 7:
                    delete_user()

                elif select == 8:
                    print("Logged Out Successfully!!!")
                    break

                else:
                    print("Invalid Input.Try again!!!")

            return

        else:
            print("Login Failed")
            attempts += 1


    print("Too many attempts!!!")


if __name__ == "__main__":
    Boss()