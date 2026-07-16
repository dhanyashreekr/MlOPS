import csv
import employee
import student


def export_employees():
    employees = employee.get_all_employees()
    if not employees:
        print("No employee found to export.")
        return

    print("\n--- Exporting Employee Details ---")
    with open('employee.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Employee ID", "Employee Name", "Department", "Employee Salary", "Experience"])
        for emp in employees:
            emp_id, name, dept, salary, experience = emp
            print(f"Exporting Employee -> Name: {name} | Dept: {dept}")
            writer.writerow([emp_id, name, dept, salary, experience])


def export_students():
    students = student.get_all_students()
    if not students:
        print("No student found to export.")
        return

    print("\n--- Exporting Student Details ---")
    with open('student.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)

        # 1. FIXED: Added "Fees" to the CSV Header Row
        writer.writerow(["Student ID", "Student Name", "Department", "Mentor ID", "Fees"])

        for stud in students:
            # 2. FIXED: Unpack 5 elements instead of 4 now that the database column exists
            stud_id, name, dept, mentor_id, fees = stud

            print(f"Exporting Student  -> Name: {name} | Dept: {dept} | Fees: ₹{fees}")

            # 3. FIXED: Write all 5 values to the file row
            writer.writerow([stud_id, name, dept, mentor_id, fees])


if __name__ == "__main__":
    # Initialize both databases and apply migrations
    employee.init_db()
    student.init_db()

    # --- UPDATED: SEEDING UP TO 10 STUDENTS ---
    existing_students = student.get_all_students()

    # If the database only has the old 3 students or is empty, let's clear and re-seed up to 10
    if len(existing_students) < 10:
        print("\n[Seeding] Populating database with a full roster of 10 students...")

        # Clear existing entries first to avoid Duplicate ID errors
        from sql import execute_query

        execute_query("DELETE FROM student")

        # Adding 10 students across different departments with varying fees
        student.add_student(101, "Alice", "CSE", mentor_id=3, fees=85000)
        student.add_student(102, "Bob", "ECE", mentor_id=3, fees=90000)
        student.add_student(103, "Charlie", "ME", mentor_id=None, fees=75000)
        student.add_student(104, "David", "CSE", mentor_id=1, fees=95000)
        student.add_student(105, "Eva", "ISE", mentor_id=2, fees=85000)
        student.add_student(106, "Frank", "ECE", mentor_id=3, fees=80000)
        student.add_student(107, "Grace", "CSE", mentor_id=1, fees=95000)
        student.add_student(108, "Henry", "ME", mentor_id=None, fees=70000)
        student.add_student(109, "Ivy", "ISE", mentor_id=2, fees=90000)
        student.add_student(110, "Jack", "CSE", mentor_id=1, fees=85000)


        print("[Seeding] 10 students successfully added to the database.")

    # Run the exports
    export_employees()
    export_students()
    print("\n>>> All Export Processes Completed Successfully.")