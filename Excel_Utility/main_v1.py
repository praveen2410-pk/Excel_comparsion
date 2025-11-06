import pandas as pd
import numpy as np

def compare_excel_files(file1, file2, report_file):
    # Read Excel files into pandas DataFrames
    excel1 = pd.ExcelFile(file1)
    excel2 = pd.ExcelFile(file2)

    # Get all sheet names from both files
    sheets1 = excel1.sheet_names
    sheets2 = excel2.sheet_names

    # Compare each sheet
    with open(report_file, 'w') as file:
        file.write(f"Comparison Results\n")
        file.write(f"File1: {file1}\n")
        file.write(f"File2: {file2}\n")

        for sheet_name in set(sheets1 + sheets2):
            file.write(f"\nSheet: {sheet_name}\n")

            # Read sheets into DataFrames
            df1 = pd.read_excel(excel1, sheet_name=sheet_name)
            df2 = pd.read_excel(excel2, sheet_name=sheet_name)

            # Check if the DataFrames have the same shape
            if df1.shape != df2.shape:
                file.write("Status: Not Identical\n")
                file.write("Reason: Different number of rows or columns\n")
                continue

            # Check each cell value for differences
            differences = []
            for index, row in df1.iterrows():
                for column in df1.columns:
                    value1 = row[column]
                    value2 = df2.at[index, column]
                    if pd.isna(value1) and pd.isna(value2):
                        continue  # If both values are NaN, consider them identical
                    if value1 != value2:
                        differences.append((index, column, value1, value2))

            if not differences:
                file.write("Status: Identical\n")
                file.write("No differences found.\n")
            else:
                file.write("Status: Not Identical\n")
                file.write("Differences:\n")
                file.write("Row, Column, File1 Value, File2 Value\n")
                for diff in differences:
                    file.write(f"{diff[0]}, {diff[1]}, {diff[2]}, {diff[3]}\n")

# Provide file paths
file_path1 = r"C:\Users\Praveenm\Documents\VS_Workstation\Excel_Utility\56676492.xlsx"
file_path2 = r"C:\Users\Praveenm\Documents\VS_Workstation\Excel_Utility\83715168.xlsx"
report_file_path = "comparison_report.csv"

# Call the function to compare Excel files and generate the report
compare_excel_files(file_path1, file_path2, report_file_path)
