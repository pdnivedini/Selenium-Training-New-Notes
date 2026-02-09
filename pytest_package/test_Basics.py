#Normal function call

# def login():
#     print("Login Successful")
#
# def logout():
#     print("Logout Successful")
#
# login()
# logout()

#####################################################################################################
#using class and object

# class Sample:
#     def login(self):
#         print("Login Successful")
#     def logout(self):
#         print("Logout Successful")
# s_obj = Sample()
# s_obj.login()
# s_obj.logout()

#####################################################################################################
#using pytest format

# def test_login():
#     print("Login Successful")
#
# def test_logout():
#     print("Logout Successful")
#####################################################################################################
# method without following pytest rule (signup)
#
# def test_login():
#     print("Login Successful")
#
# def signup():
#     print("Signup")
#
# def test_logout():
#     print("Logout Successful")
#####################################################################################################
#nested function --> pytest recognise only the outer function

# def test_login():
#     print("Login Successful")
#     def signup():
#         print("Signup")
#####################################################################################################
# in pytest failure of one test will not stop the other test execution

# def test_login():
#     prin("Login Successful")
#
# def test_signup():
#     print("Signup")
#
# def test_logout():
#     print("Logout Successful")
#####################################################################################################
# when test methods are called explicitly , it executes twice

# def test_login():
#      print("Login Successful")
#
# def test_signup():
#     print("Signup")
#
# def test_logout():
#     print("Logout Successful")
#
# test_login()
# test_logout()
# test_signup()
#####################################################################################################
# test function will not take parameters

# def test_add(a,b):
#     print(a+b)
#
# test_add(2,3)
##################################################################################################
# if same name for multiple test then pytest consider the recent one

# def test_sample():
#     print("Good Morning")
#
# def test_sample():
#     print("Good Night")
##################################################################################################
#using class --> class name not following rule then 0 item collected
#
# class TestSample:
#     def test_login(self):
#         print("Login Successful")
#     def test_signup(self):
#         print("Signup")
#     def test_logout(self):
#         print("Logout Successful")
############################################################################################
# using class and object

# class TestSample:
#     def test_login(self):
#         print("Login Successful")
#     def test_signup(self):
#         print("Signup")
#     def test_logout(self):
#         print("Logout Successful")
#
# sam_obj = TestSample()
# sam_obj.test_login()
# sam_obj.test_signup()
# sam_obj.test_logout()
#####################################################################################################

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)
driver.implicitly_wait(10)

driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)

class TestRegister:

    def test_register(self):
        driver.find_element('xpath','//a[text()="Register"]').click()

    def test_gender(self):
        driver.find_element('xpath','//input[@id="gender-female"]').click()

    def test_fname(self):
        driver.find_element('xpath','//input[@id="FirstName"]').send_keys("Nivedini")

    def test_lname(self):
        driver.find_element('xpath','//input[@id="LastName"]').send_keys("PD")

    def test_email(self):
        driver.find_element('xpath','//input[@id="Email"]').send_keys("nivedini@gmail.com")

    def test_pwd(self):
        driver.find_element('xpath','//input[@id="Password"]').send_keys("nivi@1234")

    def test_confirm_pwd(self):
        driver.find_element('xpath','//input[@id="ConfirmPassword"]').send_keys("nivi@1234")

class TestLogin:
    def test_login(self):
        driver.find_element('xpath','//a[text()="Log in"]').click()

    def test_login_email(self):
        driver.find_element('xpath','//input[@id="Email"]').send_keys("nivedini@gmail.com")

    def test_login_pwd(self):
        driver.find_element('xpath','//input[@name="Password"]').send_keys("nivedini@123")