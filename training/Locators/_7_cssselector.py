#1

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
# driver.get("https://www.saucedemo.com/")
#
# driver.find_element("css selector",'input[placeholder="Username"]').send_keys("standard_user")
# driver.find_element("css selector",'input[placeholder="Password"]').send_keys("secret_sauce")
# driver.find_element("css selector",'input[data-test="login-button"]').click()

#2 multiple occurances

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)
driver.get("https://www.facebook.com/reg/?entry_point=login&next=")

driver.find_element('css selector','input[type="text"]').send_keys("Nivedini")
driver.find_element('css selector','input[type="text"]').send_keys("PD")