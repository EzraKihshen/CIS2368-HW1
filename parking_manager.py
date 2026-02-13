import os
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME")
    )

def add_permit():
    print("Add permit functionality coming soon")
def menu():
    while True:
        print("MENU")
        print("a – Add parking permit")
        print("o – Output all parking permits info in console")
        print("q – Quit")

        choice = input("Choose an option: ").strip().lower()

        if choice == "a":
            add_permit()
        elif choice == "q":
            print("Goodbye.")
            break
        else:
            print("Option not implemented yet.\n")

if __name__ == "__main__":
    menu()
