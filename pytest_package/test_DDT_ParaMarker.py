# import time
#
# import pytest
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# wait = WebDriverWait(driver, 10)
#
# @pytest.mark.parametrize("username,password",[('standard_user','secret_sauce'),('test123','pass@123')])
# def test_login(username,password):
#     driver.get("https://www.saucedemo.com/")
#     time.sleep(2)
#
#     driver.find_element("id", "user-name").send_keys(username)
#     time.sleep(1)
#     driver.find_element("id", "password").send_keys(password)
#     time.sleep(1)
#     driver.find_element("id", "login-button").click()
#
#     try:
#         wait.until(expected_conditions.visibility_of_element_located(("xpath", '//span[text()="Products"]')))
#         print("successfull login")
#     except:
#         print("unsuccessfull login")
#
#################################################################################################################
#using xlrd(fetching data from external source)

import time

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from Excel_Data import source_demo_login

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

wait = WebDriverWait(driver, 10)

data = source_demo_login()
# un=data['un']
# pwd=data['pwd']

@pytest.mark.parametrize("username,password",[(data['un'],data['pwd'])])
def test_login(username,password):
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)

    driver.find_element("id", "user-name").send_keys(username)
    time.sleep(1)
    driver.find_element("id", "password").send_keys(password)
    time.sleep(1)
    driver.find_element("id", "login-button").click()

    try:
        wait.until(expected_conditions.visibility_of_element_located(("xpath", '//span[text()="Products"]')))
        print("successfull login")
    except:
        print("unsuccessfull login")

