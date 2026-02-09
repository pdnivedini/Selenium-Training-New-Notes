
from openpyxl import Workbook

workbook = Workbook()

worksheet=workbook.active

worksheet['A1']="Name"
worksheet['B1']="Place"
worksheet['C1']="Email_Id"
worksheet['D1']="Contact_Num"

data_list =[
    ["Nivedini","Mangalore","nivedini@gmail.com",8989989888],
    ["Nihar","Bengaluru","nihar@gmail.com",6777777666],
    ["RaviRaj","Sullia","ravi@gmail.com",8765433333]
]

for data in data_list:
    worksheet.append(data)

#workbook.save("PracticeExcel.xlsx")

workbook.save(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\TestExcel.xlsx')
