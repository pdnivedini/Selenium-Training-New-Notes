# Solution - 1

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.implicitly_wait(20)
#
# driver.get("https://www.makemytrip.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.implicitly_wait(20)
#
# driver.find_element('xpath','//span[@class="commonModal__close"]').click()
# time.sleep(4)
#
# driver.find_element('xpath', '//span[text()="Departure"]').click()
# time.sleep(2)
#
# while True:
#     month = driver.find_element('xpath','//div[@class="DayPicker-Caption"]')
#     #month = driver.find_element('xpath','//div[text()="January 2026"]')
#     #print(month.textxt)
#     if month.text == "June 2026":
#         driver.find_element('xpath','//p[text()="19"]').click()
#         break
#     else:
#         driver.find_element('xpath','//span[@aria-label="Next Month"]').click()
#####################################################################################################################
#Solution - 2

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.implicitly_wait(20)
#
# driver.get("https://www.makemytrip.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.implicitly_wait(20)
#
# driver.find_element('xpath','//span[@class="commonModal__close"]').click()
# time.sleep(4)
#
# driver.find_element('xpath', '//span[text()="Departure"]').click()
# time.sleep(2)
#
# def select_date(month,date):
#     while True:
#         try:
#             month = driver.find_element('xpath',f'//div[text()="{month}"]/../..//p[text()="{date}"]').click() #dependent and independent xpath
#             break
#         except:
#             driver.find_element('xpath', '//span[@aria-label="Next Month"]').click()
#
# select_date("May 2026",7)

###################################################################################################
#Assignents:
# 1.Go to https://www.irctc.co.in/nget/train-search, handle the calender
# Approach 1

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
# driver.implicitly_wait(10)
#
# driver.get('https://www.irctc.co.in/nget/train-search')
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//button[@class="btn btn-primary"]').click()
#
# driver.find_element('xpath','(//input[@type="text"])[3]').click()
#
# while True:
#     month = driver.find_element('xpath','//span[@class="ui-datepicker-month ng-tns-c69-9 ng-star-inserted"]')
#
#     if month.text == "March":
#         time.sleep(2)
#         driver.find_element('xpath','//a[text()="6"]').click()
#         break
#     else:
#         driver.find_element('xpath','//span[@class="ui-datepicker-next-icon pi pi-chevron-right ng-tns-c69-9"]').click()
############################################################################################################################
#Approach-2

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
# driver.implicitly_wait(10)
#
# driver.get('https://www.irctc.co.in/nget/train-search')
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//button[@class="btn btn-primary"]').click()
#
# driver.find_element('xpath','(//input[@type="text"])[3]').click()
#
# def choose_date(month,date):
#     while True:
#         try:
#             driver.find_element('xpath',f'//span[text()="{month}"]/../../..//a[text()="{date}"]').click()
#         #driver.find_element('xpath', '//span[@class="ui-datepicker-month ng-tns-c69-9 ng-star-inserted"]').click()
#
#         except:
#             driver.find_element('xpath','//span[@class="ui-datepicker-next-icon pi pi-chevron-right ng-tns-c69-9"]').click()
#
# choose_date("March",2)

###################################################################################################
# 2. Go to https://www.abhibus.com/, select the departure date
#Approach-1

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)

driver.get("https://www.abhibus.com/")
driver.maximize_window()
driver.implicitly_wait(20)

driver.find_element('xpath','(//input[@type="text"])[3]').click()

