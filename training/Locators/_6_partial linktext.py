
import time

from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://www.kushals.com/")

driver.find_element("partial link text","Bangles").click()
time.sleep(3)
driver.find_element("partial link text","92.5 Silver").click()
time.sleep(2)
driver.find_element("partial link text","Wedding Store").click()


