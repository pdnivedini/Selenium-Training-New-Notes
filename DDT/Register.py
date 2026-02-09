# using hard coded test data

#import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Register"]').click()
# driver.find_element('xpath','//input[@id="gender-female"]').click()
# driver.find_element('xpath','//input[@id="FirstName"]').send_keys("Nivedini")
# driver.find_element('xpath','//input[@id="LastName"]').send_keys("PD")
# driver.find_element('xpath','//input[@id="Email"]').send_keys("nivedini@gmail.com")
# driver.find_element('xpath','//input[@id="Password"]').send_keys("nivi@123")
# driver.find_element('xpath','//input[@id="ConfirmPassword"]').send_keys("nivi@123")
##############################################################################################
# fetching data from excel

# import time
# from selenium import webdriver
# from Read_Excel import reg_test_data
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
#
# data = reg_test_data()
#
# driver.find_element('xpath','//a[text()="Register"]').click()
# driver.find_element('xpath','//input[@id="gender-female"]').click()
# driver.find_element('xpath','//input[@id="FirstName"]').send_keys(data['fname'])
# driver.find_element('xpath','//input[@id="LastName"]').send_keys(data['lname'])
# driver.find_element('xpath','//input[@id="Email"]').send_keys(data['email_id'])
# driver.find_element('xpath','//input[@id="Password"]').send_keys('pwd')
# driver.find_element('xpath','//input[@id="ConfirmPassword"]').send_keys('confirm_pwd')
##########################################################################################################

import time
from selenium import webdriver
from Read_Excel import reg_test_data

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)
driver.implicitly_wait(10)

driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)

data = reg_test_data()
#print(data)

driver.find_element('xpath','//a[text()="Register"]').click()
time.sleep(2)
driver.find_element('xpath','//input[@id="gender-female"]').click()
driver.find_element('id','FirstName').send_keys(data['fname'])
driver.find_element('id','LastName').send_keys(data['lname'])
driver.find_element('id','Email').send_keys(data['email_id'])
driver.find_element('id','Password').send_keys(data['pwd'])
driver.find_element('id','ConfirmPassword').send_keys(data['confirm_pwd'])