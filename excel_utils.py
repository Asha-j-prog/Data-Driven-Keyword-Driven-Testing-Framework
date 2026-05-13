from openpyxl import load_workbook


# Get total rows
def row_count(file, sheet):

    workbook = load_workbook(file)
    sheet = workbook[sheet]

    return sheet.max_row


# Read data from Excel
def read_data(file, sheet, row, column):

    workbook = load_workbook(file)
    sheet = workbook[sheet]

    return sheet.cell(row=row, column=column).value


# Write result into Excel
def write_data(file, sheet, row, column, result):

    workbook = load_workbook(file)
    sheet = workbook[sheet]

    sheet.cell(row=row, column=column).value = result

    workbook.save(file)