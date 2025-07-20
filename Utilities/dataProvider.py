import openpyxl


def get_data(sheetName):
    #return[
        #["Delhi"],
        #["Dubai"],
    #]
    workbook = openpyxl.load_workbook("Excel\\testdata.xlsx")
    sheet = workbook[sheetName]
    cities = [
        row[0]
        for row in sheet.iter_rows(min_row=2, max_col=1, values_only=True)
        if row[0] is not None
    ]
    return cities