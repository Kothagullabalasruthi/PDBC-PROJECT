import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import sys

# ---------------- DATABASE CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Balasruthi@2003", 
    database="hr_analytics"
)

cursor = conn.cursor()
print("✅ Connected Successfully")

# ---------------- LOGIN SYSTEM ----------------
def login():
    print("\n===== LOGIN =====")
    username = input("Username: ")
    password = input("Password: ")

    query = "SELECT * FROM Users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()

    if user:
        print("✅ Login Successful!")
        return True
    else:
        print("❌ Invalid Credentials")
        return False

# ---------------- CREATE ----------------
def add_employee():
    emp_id = int(input("Enter Employee ID: "))
    first = input("First Name: ")
    last = input("Last Name: ")
    gender = input("Gender: ")
    hire_date = input("Hire Date (YYYY-MM-DD): ")
    dept = int(input("Department ID: "))
    salary = float(input("Salary: "))
    status = input("Status (Active/Resigned): ")

    query = """
    INSERT INTO Employees 
    (emp_id, first_name, last_name, gender, hire_date, department_id, salary, status)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (emp_id, first, last, gender, hire_date, dept, salary, status)

    cursor.execute(query, values)
    conn.commit()
    print("✅ Employee Added Successfully!")

# ---------------- READ ----------------
def view_employees():
    cursor.execute("SELECT * FROM Employees")
    rows = cursor.fetchall()

    print("\n===== EMPLOYEES =====")
    for row in rows:
        print(row)

# ---------------- UPDATE ----------------
def update_employee():
    emp_id = int(input("Enter Employee ID to Update: "))
    new_salary = float(input("Enter New Salary: "))

    query = "UPDATE Employees SET salary=%s WHERE emp_id=%s"
    cursor.execute(query, (new_salary, emp_id))
    conn.commit()

    print("✅ Salary Updated Successfully!")

# ---------------- DELETE ----------------
def delete_employee():
    emp_id = int(input("Enter Employee ID to Delete: "))

    query = "DELETE FROM Employees WHERE emp_id=%s"
    cursor.execute(query, (emp_id,))
    conn.commit()

    print("✅ Employee Deleted Successfully!")

# ---------------- VIEW DEPARTMENTS ----------------
def view_departments():
    cursor.execute("SELECT * FROM Departments")
    rows = cursor.fetchall()

    print("\n===== DEPARTMENTS =====")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]}")

# ---------------- SALARY CHART ----------------
def salary_chart():
    query = "SELECT first_name, salary FROM Employees"
    df = pd.read_sql(query, conn)

    plt.figure()
    plt.bar(df['first_name'], df['salary'])
    plt.xticks(rotation=45)
    plt.title("Employee Salary Distribution")
    plt.xlabel("Employee")
    plt.ylabel("Salary")
    plt.tight_layout()
    plt.show()

# ---------------- DEPARTMENT CHART ----------------
def department_chart():
    query = """
    SELECT d.department_name, COUNT(e.emp_id) as total
    FROM Employees e
    JOIN Departments d ON e.department_id = d.department_id
    GROUP BY d.department_name
    """
    df = pd.read_sql(query, conn)

    plt.figure()
    plt.pie(df['total'], labels=df['department_name'], autopct='%1.1f%%')
    plt.title("Department Wise Employee Distribution")
    plt.show()

# ---------------- MAIN PROGRAM ----------------
if not login():
    print("Access Denied!")
    conn.close()
    sys.exit()

while True:
    print("\n===== HR MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee Salary")
    print("4. Delete Employee")
    print("5. View Departments")
    print("6. Salary Chart")
    print("7. Department Chart")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        update_employee()
    elif choice == "4":
        delete_employee()
    elif choice == "5":
        view_departments()
    elif choice == "6":
        salary_chart()
    elif choice == "7":
        department_chart()
    elif choice == "8":
        break
    else:
        print("❌ Invalid Choice")

conn.close()
print("🔒 Connection Closed")