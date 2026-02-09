# import xlrd
#
# path = r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\TestExcel.xlsx'
#
# workbook = xlrd.open_workbook(path)
#
# worksheet = workbook.sheet_by_name("Sheet")
#
# rows = worksheet.get_rows()

#1
# for ele in rows:
#     print(ele)

#2
# for ele in rows:
#     print(ele[0],ele[1],ele[2],ele[3])

#3
# for ele in rows:
#     print(ele[0].value,ele[1].value,ele[2].value,ele[3].value)

#4
# print(next(rows))
# print(next(rows))
# print(next(rows))
# print(next(rows))

import xlrd

path= r'/training/Files/TestExcel.xlsx'

workbook=xlrd.open_workbook(path)
worksheet = workbook.sheet_by_name("Sheet")
rows=worksheet.get_rows()

for ele in rows:
    next(rows)
    print(ele[0].value,ele[1].value,ele[2].value,ele[3].value)
