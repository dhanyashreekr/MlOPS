import sqlite3
from typing import Dict
import matplotlib.pyplot as plt
import pandas as pd


def run_predictive_monitor() -> None:
    """
    Launches the data engine, aggregates parallel SQL tables via Pandas,
    and renders a dual-axis analytical workload resource chart.
    """
    print("\n" + "=" * 60)
    print("LAUNCHING PREDICTIVE MONITOR ENGINE & GRAPH PLOTTER")
    print("=" * 60)

    # Establish parallel connections to both database files
    conn_emp: sqlite3.Connection = sqlite3.connect("employee.db")
    conn_stud: sqlite3.Connection = sqlite3.connect("company.db")

    try:
        # Read SQL data streams cleanly into DataFrames
        df_employee: pd.DataFrame = pd.read_sql_query("SELECT * FROM employee", conn_emp)
        df_student: pd.DataFrame = pd.read_sql_query("SELECT * FROM student", conn_stud)

        if df_employee.empty:
            print("\n[Warning] Employee table is currently empty.")
            print("Please create employees using Option 1 in the CLI before plotting!")
            return

        # --- DATA CLEANING & NORMALIZATION LAYER ---
        # Strip trailing/leading spaces and match casing to eliminate structural discrepancies
        df_employee['department'] = df_employee['department'].astype(str).str.strip().str.upper()
        df_student['department'] = df_student['department'].astype(str).str.strip().str.upper()

        # Map mismatched variants to standardized department tags
        dept_mapping: Dict[str, str] = {
            'CSE': 'CS',
            'ECE': 'EE',
            'AIML': 'CS',
            'MECH': 'ME'
        }
        df_employee['department'] = df_employee['department'].replace(dept_mapping)
        df_student['department'] = df_student['department'].replace(dept_mapping)
        # --------------------------------------------

        # Aggregate Metrics by Department using Pandas GroupBy pipelines
        student_counts: pd.Series = df_student.groupby('department').size().rename('Total Students')
        emp_grouped: pd.DataFrame = df_employee.groupby('department').agg(
            Total_Employees=('id', 'count'),
            Avg_Experience=('experience', 'mean')
        )

        # Merge data streams into a unified analytics frame via an outer join matrix
        monitor_df: pd.DataFrame = emp_grouped.join(student_counts, how='outer').fillna(0)
        monitor_df['Total Students'] = monitor_df['Total Students'].astype(int)
        monitor_df['Total_Employees'] = monitor_df['Total_Employees'].astype(int)

        print("\n--- Processed Departmental Data Frame ---")
        print(monitor_df)

        # GENERATE PLOT VISUALIZATION
        print("\nPlotting Resource Distributions...")

        # Explicit type annotations for matplotlib objects to resolve IDE warning hints
        fig: plt.Figure
        ax1: plt.Axes
        fig, ax1 = plt.subplots(figsize=(9, 5))

        departments = monitor_df.index
        x_indexes = range(len(departments))
        width: float = 0.35

        # Primary Axis: Bar chart comparing student load vs employee headcount
        ax1.bar([x - width / 2 for x in x_indexes], monitor_df['Total Students'], width, label='Students',
                color='#3498db')
        ax1.bar([x + width / 2 for x in x_indexes], monitor_df['Total_Employees'], width, label='Employees',
                color='#2ecc71')
        ax1.set_ylabel('Headcount (Volume)', color='#2c3e50')
        ax1.set_xlabel('Departments', fontweight='bold')
        ax1.set_xticks(list(x_indexes))
        ax1.set_xticklabels(list(departments))
        ax1.legend(loc='upper left')
        ax1.grid(axis='y', linestyle='--', alpha=0.5)

        # Secondary Axis: Line graph tracking Seniority/Experience levels
        ax2: plt.Axes = ax1.twinx()
        ax2.plot(list(departments), list(monitor_df['Avg_Experience']), color='#e67e22', marker='o', linewidth=2,
                 label='Avg Experience')
        ax2.set_ylabel('Average Experience (Years)', color='#e67e22', fontweight='bold')
        ax2.tick_params(axis='y', labelcolor='#e67e22')

        plt.title('Department Resource Allotment vs Experience Assets', fontsize=14, fontweight='bold', pad=15)
        fig.tight_layout()

        # Save a high-resolution local PNG copy automatically
        plt.savefig('department_analytics_chart.png', dpi=300)
        print(">>> Analysis chart generated and saved as 'department_analytics_chart.png'")
        plt.show()

    except Exception as e:
        print(f"Visualization Pipeline Failed: {e}")
    finally:
        conn_emp.close()
        conn_stud.close()