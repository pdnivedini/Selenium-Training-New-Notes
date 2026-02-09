import time
import pytest

from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)
driver.implicitly_wait(30)

driver.get("https://www.opencart.com/")

driver.find_element('link text','Login').click()
