
import xlrd

#path = r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\DDT\reg_data.xlsx'
#
# def reg_test_data():
#     workbook = xlrd.open_workbook(path)
#     worksheet = workbook.sheet_by_name("reg")
#     rows = worksheet.get_rows()
#
#     header = next(rows)
#     d = {}
#     for ele in rows:
#         d[ele[0].value] = ele[1].value
#     return d

#{'fname': 'Sanchitha', 'lname': 'Ramesh', 'email_id': 'sanchitha@gmail.com', 'pwd': 'sanchitha@12345', 'confirm_pwd': 'sanchitha@12345'}

# for test_DDT_ParaMarker.py

path =r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\DDT\reg_data.xlsx'

def source_demo_login():
    workbook = xlrd.open_workbook(path)
    worksheet = workbook.sheet_by_name('SourceDemo')
    rows = worksheet.get_rows()

    header = next(rows)
    d = {}
    for ele in rows:
        d[ele[0].value] = ele[1].value
    return d