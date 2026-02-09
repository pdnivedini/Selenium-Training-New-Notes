
import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://www.saucedemo.com/")

driver.find_element("tag name","input").send_keys("standard_user")
driver.find_element("tag name","input").send_keys("secret_sauce")