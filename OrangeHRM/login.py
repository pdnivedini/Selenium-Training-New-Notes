import time
import pytest

from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)
driver.implicitly_wait(30)

driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

#def test_login():
driver.find_element('xpath','//input[@name="username"]').send_keys("Admin")
driver.find_element('xpath','//input[@name="password"]').send_keys("admin123")
driver.find_element('xpath','//button[@type="submit"] ').click()

#def test_addCandidate():
driver.find_element('link text','Recruitment').click()
driver.find_element('xpath','(//button[@type="button"])[5]').click()

driver.find_element('xpath','//input[@name="firstName"]').send_keys("Nivi")
driver.find_element('xpath','//input[@name="lastName"]').send_keys("NV")

driver.find_element('xpath','//div[@class="oxd-select-text-input"]').click()
time.sleep(2)
driver.find_element('xpath','//div[text()="Senior QA Lead"]').click()

driver.find_element('xpath','(//input[@class="oxd-input oxd-input--active"])[2]').send_keys("nivi@gmail.com")