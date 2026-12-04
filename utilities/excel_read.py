import openpyxl
class ExcelRead:
    def read_excel_data(self,row_no,column_no):
        work_book=openpyxl.load_workbook("C:\\Users\\User\\Downloads\\playwright_data.xlsx")
        sheet=work_book["Sheet1"]
        return sheet.cell(row=row_no,column=column_no).value

