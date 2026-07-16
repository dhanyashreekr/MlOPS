import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def generate_regression_analysis():
    # 1. Connect to the database and pull the latest records
    try:
        conn = sqlite3.connect('employee.db')
        df_emp = pd.read_sql_query("SELECT * FROM employee", conn)
        df_stud = pd.read_sql_query("SELECT * FROM student", conn)
        conn.close()
    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print("💡 Make sure you run 'python csv_export.py' first to initialize the database!")
        return

    # Standardize department names to match the core layout
    for df in [df_emp, df_stud]:
        df['department'] = df['department'].replace({'CS': 'CSE', 'EE': 'ECE', 'EEE_Tag': 'EEE'})

    # 2. Aggregate student counts and total fee revenue per department
    dept_revenue = df_stud.groupby('department').agg(
        Total_Students=('student_id', 'count'),
        Total_Revenue=('fees', 'sum')
    ).reset_index()

    # Sort sequence structurally (CSE, ECE, ISE, ME)
    sort_order = {'CSE': 0, 'ECE': 1, 'ISE': 2, 'ME': 3}
    dept_revenue['sort_index'] = dept_revenue['department'].map(sort_order).fillna(99)
    dept_revenue = dept_revenue.sort_values('sort_index').reset_index(drop=True)

    print("📊 Current Department Aggregates:")
    print(dept_revenue[['department', 'Total_Students', 'Total_Revenue']].to_string(index=False))

    # 3. Perform Linear Regression using NumPy instead of SciPy
    X = dept_revenue['Total_Students'].values
    Y = dept_revenue['Total_Revenue'].values

    # polyfit(X, Y, 1) calculates a 1st-degree polynomial (y = mx + c)
    slope, intercept = np.polyfit(X, Y, 1)

    # Calculate R² score manually
    y_pred = slope * X + intercept
    y_mean = np.mean(Y)
    ss_tot = np.sum((Y - y_mean) ** 2)
    ss_res = np.sum((Y - y_pred) ** 2)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0.0

    print("\n📈 Linear Regression Trend Formula:")
    print(f"   Predicted Revenue = (₹{slope:,.2f} * Students) + ₹{intercept:,.2f}")
    print(f"   R² Fit Score: {r_squared:.2f}")

    # 4. Plot the Regression Line and Scatter Points
    plt.figure(figsize=(10, 6))

    # Plot real data points
    plt.scatter(X, Y, color='#ea4335', s=120, zorder=3, label='Actual Departments')

    # Text annotations for each department dot
    for i, row in dept_revenue.iterrows():
        plt.annotate(
            row['department'],
            (row['Total_Students'] + 0.05, row['Total_Revenue'] + 12000),
            fontsize=11,
            fontweight='bold'
        )

    # Plot the calculated regression trendline
    x_line = np.linspace(min(X) - 1, max(X) + 1, 100)
    y_line = slope * x_line + intercept
    plt.plot(x_line, y_line, color='#1f77b4', linestyle='--', linewidth=2.5, label=f'Trend Line (R² = {r_squared:.2f})')

    # Chart formatting and design polish
    plt.title('Financial Forecasting: Linear Regression of Student Count vs Revenue', fontsize=13, fontweight='bold',
              pad=15)
    plt.xlabel('Number of Enrolled Students', fontsize=11, fontweight='bold')
    plt.ylabel('Total Revenue (in ₹)', fontsize=11, fontweight='bold')
    plt.gca().get_yaxis().set_major_formatter(plt.FuncFormatter(lambda val, loc: f"₹{int(val):,}"))
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(loc='upper left', fontsize=10)

    plt.xlim(min(X) - 0.5, max(X) + 0.8)
    plt.ylim(0, max(Y) + 150000)

    # Save output image file
    output_filename = 'revenue_linear_regression.png'
    plt.savefig(output_filename, bbox_inches='tight', dpi=150)
    plt.close()
    print(f"\n🎨 Success! Regression analysis graph saved to '{output_filename}'")


if __name__ == '__main__':
    generate_regression_analysis()