import sys
import employee
import student
import predict_monitor

def clean_input(prompt=""):
    """
    Custom input handler. If the script detects that input is being piped
    from a batch file (non-interactive standard input), it manually prints
    a newline after the prompt to prevent text compression in the terminal.
    """
    user_input = input(prompt)

    if not sys.stdin.isatty():
        print()
    return user_input

# Initialize the employee database table structure at startup
employee.init_db()

while True:
    print("\n=== Welcome to Company Database System ===")
    print("1. Create Employee")
    print("2. Remove Employee")
    print("3. Update Employee")
    print("4. Read Employee")
    print("5. Run Pandas Student/Employee Analysis")
    print("6. Launch Predictive Monitor Engine")
    print("7. Exit")

    try:
        c = int(clean_input("\nEnter the action you want to perform : "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    match c:
        case 1:
            try:
                n = int(clean_input("Enter the number of employees to add: "))
                for i in range(n):
                    print(f"\n--- Data for Employee {i + 1} ---")
                    emp_id = int(clean_input("Enter Employee ID: "))
                    name = clean_input("Enter Employee Name: ")
                    dept = clean_input("Enter Department: ")
                    salary = int(clean_input("Enter Salary: "))
                    experience = int(clean_input("Enter Experience (Years): "))

                    employee.add_employee(emp_id, name, dept, salary, experience)
                print("Process completed!")
            except ValueError:
                print("Invalid numeric input. Skipping remaining operations.")

        case 2:
            try:
                id_to_remove = int(clean_input("Enter the ID of the employee to remove: "))
                if employee.remove_employee(id_to_remove):
                    print(f"Employee with ID {id_to_remove} has been removed.")
                else:
                    print("Employee ID not found.")
            except ValueError:
                print("Invalid ID format.")

        case 3:
            try:
                id_to_update = int(clean_input("Enter the ID of the employee you want to update: "))
                current_name = employee.get_employee_name(id_to_update)

                if current_name:
                    print(f"Updating details for {current_name}:")
                    new_name = clean_input("Enter new name: ")
                    new_dept = clean_input("Enter new department: ")
                    new_salary = int(clean_input("Enter new salary: "))
                    new_exp = int(clean_input("Enter new experience: "))

                    employee.update_employee(id_to_update, new_name, new_dept, new_salary, new_exp)
                    print("Employee updated successfully!")
                else:
                    print("Employee ID not found.")
            except ValueError:
                print("Invalid input for numeric values.")

        case 4:
            rows = employee.get_all_employees()
            if not rows:
                print("The employee list is currently empty.")
            else:
                print("\n--- Employee List ---")
                for idx, (emp_id, name, dept, salary, experience) in enumerate(rows, 1):
                    print(f"{idx}. ID: {emp_id} | Name: {name} | Dept: {dept} | Salary: ${salary} | Exp: {experience} yrs")

        case 5:
            print("\n" + "="*50)
            print("RUNNING PANDAS STUDENT-EMPLOYEE RELATIONSHIP ANALYSIS...")
            print("="*50)
            try:
                student.run_analysis()
            except AttributeError:
                print("[Error] Make sure student.py has a function named 'run_analysis()'.")
            except Exception as e:
                print(f"An error occurred during analysis: {e}")
            print("="*50)

        case 6:
            try:
                predict_monitor.run_predictive_monitor()
            except AttributeError:
                print("[Error] Make sure predict_monitor.py has a function named 'run_predictive_monitor()'.")
            except Exception as e:
                print(f"An error occurred during predictive monitoring: {e}")

        case 7:
            print("Exiting the system. Goodbye!")
            break

        case _:
            print("Invalid choice! Please select an option between 1 and 7.")