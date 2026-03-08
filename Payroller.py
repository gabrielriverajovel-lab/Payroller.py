"""
program: payroll.py
ch4 example
2/27/26

Payroll app that reads employee data from a text file,
calculates earnings, and outputs payroll info in tabular format.
"""

import os
import time

# Get the directory where the script is located
fileDir = os.path.dirname(os.path.abspath(__file__))

# Ask user for the payroll file name
fileName = input("Please type the name of the payroll file you wish to process >> ").strip()

# Build full path
filePath = os.path.join(fileDir, fileName)

# Keep asking until a valid file is entered
while not os.path.isfile(filePath):
    fileName = input(f"Sorry! {fileName} does NOT exist!\nPlease enter a VALID payroll file name >> ").strip()
    filePath = os.path.join(fileDir, fileName)

print("\nProcessing the payroll data...")
time.sleep(2)

# Open the file
dataFile = open(filePath, "r")

# Print table header
print()
print("%-16s%9s%8s%12s" % ("Last Name", "Wage", "Hours", "Earnings"))
print("-" * 50)

# Track total payroll
totalPayroll = 0

# Read and process each line
for line in dataFile:
    line = line.strip()

    # Skip blank lines
    if line != "":
        parts = line.split()

        # Make sure each line has exactly 3 values
        if len(parts) == 3:
            lastName = parts[0]
            wage = float(parts[1])
            hours = float(parts[2])

            earnings = wage * hours
            totalPayroll += earnings

            print("%-16s%9.2f%8.2f%12.2f" % (lastName, wage, hours, earnings))

# Close the file
dataFile.close()

print("-" * 50)
print("%-16s%29.2f" % ("Total Payroll:", totalPayroll))

input("\nPress Enter to exit...")