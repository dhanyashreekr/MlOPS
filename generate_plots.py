import matplotlib.pyplot as plt
import employee
import student

def save_financial_distribution_chart():
    # 1. Gather live information from your updated 10-student database
    all_employees = employee.get_all_employees()
    all_students = student.get_all_students()

    # Calculate current total annual fees collected
    current_fees = sum(stud[4] for stud in all_students)

    # 2. Simulate the high salary test case (6 Lakhs per employee per year)
    # 3 employees * 600,000 = 1,800,000 annual expense
    simulated_salary_cost = len(all_employees) * 600000 if len(all_employees) > 0 else 1800000

    # 3. Plot configuration
    labels = [
        f'Annual Revenue\n({len(all_students)} Students)',
        f'Annual Expense\n({len(all_employees)} Employees Target)'
    ]
    amounts = [current_fees, simulated_salary_cost]
    colors = ['#4caf50', '#f44336'] # Green for revenue, Red for high expenses

    plt.figure(figsize=(9, 6))
    bars = plt.bar(labels, amounts, color=colors, width=0.45, edgecolor='black', linewidth=1.2)

    # Add value numbers explicitly above the bars with rupee symbol formatting
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, height + 40000,
                 f"₹{height:,.2f}", ha='center', va='bottom', fontweight='bold', fontsize=11)

    # 4. Formatting titles and grids to show it is a YEARLY calculation
    plt.title('ANNUAL COLLEGE BUDGET DISTRIBUTION PLOT\n(Total Yearly Fees vs. Yearly 6 Lakh Salary Target)', fontsize=14, fontweight='bold', pad=20)
    plt.ylabel('Financial Capital Per Year (in ₹)', fontsize=12, fontweight='bold')
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # Give space at the top so numbers fit comfortably
    plt.ylim(0, max(amounts) * 1.2)

    # Save chart image to your day1 directory
    output_filename = 'financial_gap_analysis.png'
    plt.savefig(output_filename, bbox_inches='tight', dpi=150)
    plt.close()

    print(f"📊 Success! New bar chart saved into your project as '{output_filename}'")

if __name__ == "__main__":
    # Ensure databases are initialized and migrated before running analytics
    employee.init_db()
    student.init_db()

    # Generate and save the distribution graph
    save_financial_distribution_chart()