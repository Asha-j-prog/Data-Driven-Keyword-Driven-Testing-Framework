from openpyxl import Workbook


# Create workbook
workbook = Workbook()

# Select active sheet
sheet = workbook.active

# Rename sheet
sheet.title = "Sheet1"


# Create headings
sheet.cell(row=1, column=1).value = "Test ID"
sheet.cell(row=1, column=2).value = "Username"
sheet.cell(row=1, column=3).value = "Password"
sheet.cell(row=1, column=4).value = "Result"


# Add test data
sheet.cell(row=2, column=1).value = "TC01"
sheet.cell(row=2, column=2).value = "Admin"
sheet.cell(row=2, column=3).value = "admin123"

sheet.cell(row=3, column=1).value = "TC02"
sheet.cell(row=3, column=2).value = "Admin1"
sheet.cell(row=3, column=3).value = "admin123"

sheet.cell(row=4, column=1).value = "TC03"
sheet.cell(row=4, column=2).value = "Admin"
sheet.cell(row=4, column=3).value = "wrong123"

sheet.cell(row=5, column=1).value = "TC04"
sheet.cell(row=5, column=2).value = "wrong"
sheet.cell(row=5, column=3).value = "wrong"


# Save Excel file
workbook.save("login_data.xlsx")

print("Excel file created successfully")