import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://www.saucedemo.com/")

driver.find_element("class name","input_error.form_input").send_keys("standard_user")
driver.find_element("id","password").send_keys("secret_sauce")
driver.find_element("class name","submit-button.btn_action").click()
time.sleep(2)
# driver.find_element("id","react-burger-menu-btn").click()
# time.sleep(2)
# #driver.find_element("class name","bm-item.menu-item").click() #logout
# driver.find_element("id","logout_sidebar_link").click() #logout
# time.sleep(3)
# driver.close()