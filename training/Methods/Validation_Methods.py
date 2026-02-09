#is_displayed()

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/register")
# time.sleep(2)
#
# books_1=driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').is_displayed()
# print(books_1)   #True
#
# books_2=driver.find_element('xpath','(//a[contains(text(),"Books")])[2]').is_displayed()
# print(books_2)   #False
#################################################################################################

#is enabled()

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.instagram.com/accounts/emailsignup/")
# time.sleep(2)
#
# fb_button=driver.find_element('xpath','//button[@type="button"]').is_enabled()
# print(fb_button)
# time.sleep(2)
# signup_btn = driver.find_element('xpath','//button[@type="submit"]').is_enabled()
# print(signup_btn)
##############################################################################################

#is_selected

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://demowebshop.tricentis.com/register")
time.sleep(2)

btn_male=driver.find_element('id','gender-male').is_selected()
print(btn_male)
time.sleep(2)
driver.find_element('id','gender-male').click()
btn_male2=driver.find_element('id','gender-male').is_selected()
print(btn_male2)
