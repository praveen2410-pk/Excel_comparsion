import pandas as pd
import numpy as np
import re

def strip_non_numeric(value):
    # Remove any non-numeric characters from the value
    return re.sub(r'\D', '', str(value))

def compare_excel_files(source_file, target_file, report_file):
    # Read Excel files into pandas DataFrames
    source_df = pd.read_excel(source_file, sheet_name=None)
    target_df = pd.read_excel(target_file, sheet_name=None)

    with open(report_file, 'w') as report:
        report.write("Comparison Results\n")
        report.write(f"Source File: {source_file}\n")
        report.write(f"Target File: {target_file}\n\n")

        # Iterate over all sheets in the source file
        for sheet_name in source_df.keys():
            report.write(f"Sheet: {sheet_name}\n")
            source_sheet = source_df[sheet_name]
            target_sheet = target_df.get(sheet_name)

            if target_sheet is None:
                report.write("Status: Sheet missing in target file\n\n")
                continue

            # logic to compare values
            for index, (source_value, target_value) in enumerate(zip(source_sheet.values.flatten(), target_sheet.values.flatten())):
                report.write(f"Row {index + 1}:\n")
                report.write(f"Source Value: {source_value}\n")
                report.write(f"Target Value: {target_value}\n")

                source_value_stripped = strip_non_numeric(source_value)
                target_value_stripped = strip_non_numeric(target_value)

                if (pd.isna(source_value) or source_value == '0') and (pd.isna(target_value) or target_value == '0'):
                    report.write("Status: Data match\n\n")
                elif source_value == target_value:
                    report.write("Status: Data match\n\n")
                elif pd.isna(source_value) and target_value in source_sheet.values.flatten():
                    report.write("Status: Data match with alignment issue\n\n")
                elif pd.isna(target_value) and source_value in target_sheet.values.flatten():
                    report.write("Status: Data match with alignment issue\n\n")
                elif source_value == '-' and target_value in source_sheet.values.flatten():
                    report.write("Status: Data match with alignment issue\n\n")
                elif target_value == '-' and source_value in target_sheet.values.flatten():
                    report.write("Status: Data match with alignment issue\n\n")
                elif (source_value == '-' or target_value == '-') and ('-' in source_sheet.values.flatten() or '-' in target_sheet.values.flatten()):
                    report.write("Status: Data match with alignment issue\n\n")
                elif source_value in target_sheet.values.flatten() and target_value in source_sheet.values.flatten():
                    report.write("Status: Data match with alignment issue\n\n")
                elif pd.isna(source_value):
                    report.write("Status: Data mismatch delection\n\n")
                elif pd.isna(target_value):
                    report.write("Status: Data mismatch Insertion\n\n")
                else:
                    report.write("Status: Data mismatch\n\n")

    print("Comparison report generated successfully.")

# Provide file paths
source_file_path = r"C:\Users\Praveenm\Documents\VS_Workstation\Excel_Utility\56676492.xlsx"
target_file_path = r"C:\Users\Praveenm\Documents\VS_Workstation\Excel_Utility\83715168.xlsx"
report_file_path = "comparison_report.csv"

# Call the function to compare Excel files and generate the report
compare_excel_files(source_file_path, target_file_path, report_file_path)
