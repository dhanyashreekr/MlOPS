import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import employee
import student

def run_comprehensive_financial_analysis(simulated_salary_target=600000):
    print("🔄 [Data Collection] Querying records from database tables...")
    all_employees = employee.get_all_employees()
    all_students = student.get_all_students()

    df_emp = pd.DataFrame(all_employees, columns=['id', 'name', 'department', 'salary', 'experience'])
    df_stud = pd.DataFrame(all_students, columns=['student_id', 'name', 'department', 'mentor_id', 'fees'])

    # Standardize department names to match layout formats (CS->CSE, EE->ECE, EEE_Tag->EEE)
    for df in [df_emp, df_stud]:
        df['department'] = df['department'].replace({'CS': 'CSE', 'EE': 'ECE', 'EEE_Tag': 'EEE'})

    # Apply simulated salary threshold (6 Lakhs per employee)
    df_emp['salary'] = simulated_salary_target

    print("🗂️ [Data Processing] Calculating financial targets...")
    dept_expenses = df_emp.groupby('department')['salary'].sum().reset_index(name='Total_Expense')
    dept_revenue = df_stud.groupby('department')['fees'].sum().reset_index(name='Total_Revenue')

    summary_df = pd.merge(dept_expenses, dept_revenue, on='department', how='outer').fillna(0)

    # 🔧 UPDATED: Sort order matches your problem statement explicitly (CSE, ECE, EEE)
    sort_order = {'CSE': 0, 'ECE': 1, 'EEE': 2, 'ME': 3}
    summary_df['sort_index'] = summary_df['department'].map(sort_order).fillna(99)
    summary_df = summary_df.sort_values('sort_index').reset_index(drop=True)

    # Ensure all target inputs exist in plot data frame to maintain strict visualization sequence
    for dept in ['CSE', 'ECE', 'EEE']:
        if dept not in summary_df['department'].values:
            new_row = pd.DataFrame([{'department': dept, 'Total_Expense': 0, 'Total_Revenue': 0, 'sort_index': sort_order[dept]}])
            summary_df = pd.concat([summary_df, new_row], ignore_index=True)
    summary_df = summary_df.sort_values('sort_index').reset_index(drop=True)

    print("🎨 [Visualization] Generating vertical grouped bar plot...")
    fig, ax = plt.subplots(figsize=(11, 6))

    departments = summary_df['department'].tolist()
    x = np.arange(len(departments))
    width = 0.35  # width of the bars

    # Plot left side data: Expenses (Blue) and Revenue (Orange) attached side-by-side
    rects1 = ax.bar(x - width / 2, summary_df['Total_Expense'], width, label='Salary Expense',
                    color='#1f77b4', edgecolor='black', alpha=0.9)
    rects2 = ax.bar(x + width / 2, summary_df['Total_Revenue'], width, label='Student Fee Revenue',
                    color='#ff7f0e', edgecolor='black', alpha=0.9)

    # 🛠️ Y-AXIS CONFIGURATION (Currency values climbing in 50,000 steps)
    max_val = max(summary_df['Total_Expense'].max(), summary_df['Total_Revenue'].max())
    upper_y = max(700000, int(max_val) + 100000)
    ax.set_yticks(np.arange(0, upper_y, 50000))
    ax.set_yticklabels([f"₹{val:,}" for val in np.arange(0, upper_y, 50000)])
    ax.set_ylabel('Financial Volume (in ₹)', fontsize=11, fontweight='bold', color='black')
    ax.set_ylim(0, upper_y)
    ax.grid(axis='y', linestyle='--', alpha=0.4)

    # Label X-Axis categories cleanly
    ax.set_xticks(x)
    ax.set_xticklabels(departments, fontweight='bold', fontsize=11)
    ax.set_xlabel('Departments', fontsize=11, fontweight='bold')

    # Title & Legend management matching the guide's aesthetic layout
    plt.title('Department Resource Allotment: Expenses vs Revenue', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', frameon=True)

    output_filename = 'department_budget_forecast.png'
    plt.savefig(output_filename, bbox_inches='tight', dpi=150)
    plt.close()

    print(f"📊 Success! Clean bar chart saved as '{output_filename}'")


if __name__ == "__main__":
    employee.init_db()
    student.init_db()
    run_comprehensive_financial_analysis(simulated_salary_target=600000)