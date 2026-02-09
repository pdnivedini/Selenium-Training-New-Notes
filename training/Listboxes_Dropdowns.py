# single select listbox

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# listbox_car = driver.find_element('xpath','//select[@id="standard_cars"]')
#
# obj_select=Select(listbox_car)
#
# obj_select.select_by_index(3)
# time.sleep(2)
# obj_select.select_by_index(10)
# time.sleep(2)

#obj_select.deselect_by_index(10)

# obj_select.select_by_value("hda")
# time.sleep(2)
# obj_select.select_by_value("nin")
# time.sleep(2)
#
# obj_select.select_by_visible_text("Volvo")
# time.sleep(2)
################################################################################################################

# Multi select listbox

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# mult_car = driver.find_element('xpath','//select[@id="multiple_cars"]')
#
# obj_multicar = Select(mult_car)

# obj_multicar.select_by_index(1)
# obj_multicar.select_by_index(2)
# obj_multicar.select_by_index(3)
# time.sleep(3)

##deselect

# obj_multicar.deselect_by_index(2)
# time.sleep(2)
# obj_multicar.deselect_by_value("aud")
# time.sleep(2)
# obj_multicar.deselect_by_visible_text("Ford")
# time.sleep(3)
#
# obj_multicar.select_by_value("aud")
# time.sleep(1)
# obj_multicar.select_by_value("for")
# time.sleep(1)
# obj_multicar.select_by_value("min")
# time.sleep(2)
#
# obj_multicar.deselect_by_value("for")
# obj_multicar.deselect_by_index(1)
# obj_multicar.deselect_by_visible_text("Mini")

# obj_multicar.select_by_visible_text("Land Rover")
# obj_multicar.select_by_visible_text("Mercedes")
# obj_multicar.select_by_visible_text("Volvo")
# time.sleep(2)
#
# obj_multicar.deselect_by_visible_text("Land Rover")
# time.sleep(1)
# obj_multicar.deselect_by_value("merc")
# time.sleep(2)
# obj_multicar.deselect_by_index(11)
###############################################################################################################
# is_multiple

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# single_car = driver.find_element('xpath','//select[@id="standard_cars"]')
# obj_singlecar = Select(single_car)
#
# mult_car = driver.find_element('xpath','//select[@id="multiple_cars"]')
# obj_multicar = Select(mult_car)
#
# print(obj_singlecar.is_multiple)
# print(obj_multicar.is_multiple)
############################################################################################################
# all_selected_options

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# single_car = driver.find_element('xpath','//select[@id="standard_cars"]')
# obj_singlecar = Select(single_car)
#
# obj_singlecar.select_by_index(2)
# obj_singlecar.select_by_index(4)
# obj_singlecar.select_by_index(5)
#
# element=obj_singlecar.all_selected_options
# for ele in element:
#     print(ele.text)
# for single select the last selected element will be given as output

# mult_car = driver.find_element('xpath','//select[@id="multiple_cars"]')
# obj_multicar = Select(mult_car)
#
# obj_multicar.select_by_index(2)
# obj_multicar.select_by_index(3)
# obj_multicar.select_by_index(5)
#
# element = obj_multicar.all_selected_options
#
# for ele in element:
#     print(ele.text)
##############################################################################################
#deselect_all()

# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# mult_car = driver.find_element('xpath','//select[@id="multiple_cars"]')
# obj_multicar = Select(mult_car)
#
# obj_multicar.select_by_index(1)
# obj_multicar.select_by_value("bmw")
# obj_multicar.select_by_visible_text("Ford")
# time.sleep(2)
#
# obj_multicar.deselect_all()
################################################################################################################
#options
# import time
# from selenium import webdriver
# from selenium.webdriver.support.select import Select
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
# time.sleep(2)
# driver.maximize_window()
#
# single_car = driver.find_element('xpath','//select[@id="standard_cars"]')
# obj_singlecar = Select(single_car)
# list_items = obj_singlecar.options
#
# for list_item in list_items:
#     print(list_item.text)
# print(len(list_items))
#
# mult_car = driver.find_element('xpath','//select[@id="multiple_cars"]')
# obj_multicar = Select(mult_car)
#
# list_items = obj_multicar.options
#
# for item in list_items:
#     print(item.text)
#
# print(len(list_items))
################################################################################################################
# Normal list boxes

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
#
# driver.find_element('xpath','//button[@class="btn btn-primary"]').click()
#
# driver.find_element('xpath','(//div[@role="button"])[1]').click()
# driver.find_element('xpath','//span[text()="AC 3 Tier (3A)"]').click()
#
# driver.find_element('xpath','(//div[@role="button"])[2]').click()
# driver.find_element('xpath','//span[text()="TATKAL"]').click()
##########################################################################################################
# ASSIGNMENTS
# 1.  Go to https://www.facebook.com/r.php?entry_point=login, select date, month and year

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
# driver.get("https://www.facebook.com/r.php?entry_point=login")
# driver.maximize_window()
#
# fb_date = driver.find_element('xpath','//select[@name="birthday_day"]')
# obj_date = Select(fb_date)
# obj_date.select_by_value("6")
#
# fb_month = driver.find_element('xpath','//select[@name="birthday_month"]')
# obj_month = Select(fb_month)
# obj_month.select_by_index(3)
#
# fb_year = driver.find_element('xpath','//select[@name="birthday_year"]')
# obj_year = Select(fb_year)
# obj_year.select_by_visible_text("1986")
# time.sleep(3)
##########################################################################################################

# 2.  Go to demo.html, select all the elements from the single-select listbox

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
# driver.get(r"file:///C:/Users/user/PycharmProjects/Selenium_Training/pythonProject/training/Files/demo.html")
#
# lb1 = driver.find_element('xpath','//select[@id="standard_cars"]')
# obj_lb=Select(lb1)
#
# lb_items=obj_lb.options
# #print(lb_items)
# #print(len(lb_items))
#
# for i in range(1,12):
#     obj_lb.select_by_index(i)
#     time.sleep(2)
##########################################################################################################
# 3.  Go to demo.html, select all the checkboxes using find_elements

import time
from selenium import webdriver
from selenium.webdriver.support.select import Select

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)
driver.implicitly_wait(10)

driver.get(r"file:///C:/Users/user/PycharmProjects/Selenium_Training/pythonProject/training/Files/demo.html")

for cb in range(1,10):
    driver.find_element('xpath',f'(//input[@type="checkbox"])[{cb}]').click()




