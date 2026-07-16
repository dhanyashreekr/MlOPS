import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import employee
import student


def run_comprehensive_financial_analysis(simulated_salary_target=600000):
    print("🔄 [Step 1 & 2: Data Collection] Querying records from database tables...")
    all_employees = employee.get_all_employees()
    all_students = student.get_all_students()

    df_emp = pd.DataFrame(all_employees, columns=['id', 'name', 'department', 'salary', 'experience'])
    df_stud = pd.DataFrame(all_students, columns=['student_id', 'name', 'department', 'mentor_id', 'fees'])

    # Standardize department names
    for df in [df_emp, df_stud]:
        df['department'] = df['department'].replace({'CS': 'CSE', 'EE': 'ECE', 'EEE_Tag': 'EEE'})

    # Impose simulated salary target
    df_emp['salary'] = simulated_salary_target
    # Default mentor capacity (15 students per mentor) if not explicitly in DB
    df_emp['mentor_capacity'] = 15

    # 1. Calculate salary expenses and total capacity per department
    dept_expenses = df_emp.groupby('department').agg(
        Employees=('id', 'count'),
        Total_Expense=('salary', 'sum'),
        Total_Capacity=('mentor_capacity', 'sum')
    ).reset_index()

    # 2. Calculate total fee revenue and total student count per department
    dept_revenue = df_stud.groupby('department').agg(
        Total_Students=('student_id', 'count'),
        Total_Revenue=('fees', 'sum')
    ).reset_index()

    # 3. Merge employee and student data by department
    summary_df = pd.merge(dept_expenses, dept_revenue, on='department', how='outer').fillna(0)

    # Sort sequence (CSE, ECE, ISE, ME)
    sort_order = {'CSE': 0, 'ECE': 1, 'ISE': 2, 'ME': 3}
    summary_df['sort_index'] = summary_df['department'].map(sort_order).fillna(99)
    summary_df = summary_df.sort_values('sort_index').reset_index(drop=True)

    # 4. Calculate core metrics
    summary_df['Profit_Loss'] = summary_df['Total_Revenue'] - summary_df['Total_Expense']

    # Capacity Utilization (%) = (students / capacity) * 100
    summary_df['Capacity_Utilization'] = 0.0
    mask_cap = summary_df['Total_Capacity'] > 0
    summary_df.loc[mask_cap, 'Capacity_Utilization'] = (summary_df.loc[mask_cap, 'Total_Students'] / summary_df.loc[
        mask_cap, 'Total_Capacity']) * 100

    # Students per Mentor = students / employees
    summary_df['Students_Per_Mentor'] = 0.0
    mask_emp = summary_df['Employees'] > 0
    summary_df.loc[mask_emp, 'Students_Per_Mentor'] = summary_df.loc[mask_emp, 'Total_Students'] / summary_df.loc[
        mask_emp, 'Employees']

    # 5. Suggest whether additional employees are required based on utilization
    summary_df['Suggestion'] = summary_df['Capacity_Utilization'].apply(
        lambda x: 'Add more employees' if x > 100 else 'No requirement'
    )

    # Print clean text summary to console
    print("\n" + "=" * 85)
    print("                     DEPARTMENT FINANCIAL & CAPACITY ANALYSIS")
    print("=" * 85)
    print(summary_df[['department', 'Total_Expense', 'Total_Revenue', 'Profit_Loss', 'Capacity_Utilization',
                      'Suggestion']].to_string(index=False))
    print("=" * 85)

    # 6. Plot the results in a grouped bar chart
    print("\n🎨 [Step 6: Plotting] Generating analytical results visualization...")
    fig, ax1 = plt.subplots(figsize=(10, 6))

    departments = summary_df['department'].tolist()
    x = np.arange(len(departments))
    width = 0.45

    # 🛠️ FIXED DEPARTMENT COLOR MAPPING
    # Mapping colors: CSE -> Red, ECE -> Blue, ISE (serving as EEE/ISE) -> Yellow, ME -> Green
    color_map = {
        'CSE': '#ea4335',  # Red
        'ECE': '#1f77b4',  # Blue
        'ISE': '#fbbc05',  # Yellow
        'EEE': '#fbbc05',  # Yellow (fallback if tagged EEE)
        'ME': '#34a853'  # Green
    }
    bar_colors = [color_map.get(dept, '#7f7f7f') for dept in departments]

    # Plot Profit/Loss with department-specific custom colors
    bars = ax1.bar(x, summary_df['Profit_Loss'], width, color=bar_colors, edgecolor='black', alpha=0.9)

    ax1.set_ylabel('Profit / Loss Scale (in ₹)', fontsize=11, fontweight='bold')
    ax1.axhline(0, color='black', linewidth=0.8, linestyle='--')  # Zero baseline

    # Format Y-axis with commas and currency symbol
    min_val = summary_df['Profit_Loss'].min()
    max_val = summary_df['Profit_Loss'].max()
    ax1.set_ylim(min(min_val - 100000, -500000), max(max_val + 100000, 100000))
    ax1.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda val, loc: f"₹{int(val):,}"))

    # Set X-Axis labels
    ax1.set_xticks(x)
    ax1.set_xticklabels(departments, fontweight='bold', fontsize=11)
    ax1.set_xlabel('Departments', fontsize=11, fontweight='bold')

    # Title & Output
    plt.title('Department Resource Allotment: Profit/Loss Ledger', fontsize=13, fontweight='bold', pad=15)
    ax1.grid(axis='y', linestyle='--', alpha=0.3)

    output_filename = 'department_budget_forecast.png'
    plt.savefig(output_filename, bbox_inches='tight', dpi=150)
    plt.close()
    print(f"📊 Success!                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         Custom colored visualization saved to '{output_filename}'")


if __name__ == "__main__":
    employee.init_db()
    student.init_db()
    run_comprehensive_financial_analysis()