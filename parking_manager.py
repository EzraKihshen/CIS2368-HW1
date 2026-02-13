import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

# Always load .env from the same directory as this script
ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_PATH)


def get_connection():
    # Validate env vars so we don't silently fall back to localhost/root
    required = ["DB_HOST", "DB_USER", "DB_PASS", "DB_NAME"]
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise RuntimeError(
            f"Missing env vars: {missing}. "
            f"Make sure .env exists at: {ENV_PATH}"
        )

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME"),
    )


def add_permit():
    db = get_connection()
    cursor = db.cursor()

    fullname = input("Enter full name: ")
    studentid = input("Enter student ID: ")
    vehicleplate = input("Enter vehicle plate: ")
    vehiclemake = input("Enter vehicle make: ")
    vehiclemodel = input("Enter vehicle model: ")
    permittype = input("Enter permit type: ")

    sql = """
        INSERT INTO parkingpermit
        (fullname, studentid, vehicleplate, vehiclemake, vehiclemodel, permittype)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (fullname, studentid, vehicleplate, vehiclemake, vehiclemodel, permittype)

    cursor.execute(sql, values)
    db.commit()

    cursor.close()
    db.close()

    print("Parking permit added successfully!\n")


def output_permits():
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM parkingpermit")
    results = cursor.fetchall()

    print("\nAll Parking Permits:")
    for row in results:
        print(row)
    print()

    cursor.close()
    db.close()


def menu():
    while True:
        print("MENU")
        print("a – Add parking permit")
        print("o – Output all parking permits info in console")
        print("q – Quit")

        choice = input("Choose an option: ").strip().lower()

        if choice == "a":
            add_permit()
        elif choice == "o":
            output_permits()
        elif choice == "q":
            print("Goodbye.")
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    menu()
