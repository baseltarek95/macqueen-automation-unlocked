import openpyxl

def getRowCount(path,sheetName):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    return sheet.max_row

def getColCount(path,sheetName):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    return sheet.max_column


def setCellData(path,sheetName,rowNum,colNum,data):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    sheet.cell(row=rowNum,column=colNum).value = data
    workbook.save(path)


def getCellData(path,sheetName,rowNum,colNum):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetName]
    cell = sheet.cell(row=rowNum, column=colNum).value
    return cell

path = ".//Excel//testdata.xlsx"
sheetName= "LoginTest"
rows = getRowCount(path,sheetName)
cols = getColCount(path,sheetName)

setCellData(path,sheetName,1,4,"Hello")
print(getCellData(path,sheetName,1,4))
