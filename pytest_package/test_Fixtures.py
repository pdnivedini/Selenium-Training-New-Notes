import pytest


#using the actual decorator

# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good Morning")
#         func(*args, **kwargs)
#         print("Good Night")
#     return wrapper
#
# @outer
# def test_login():
#     print("Login Executing")
#
# @outer
# def test_logout():
#     print("Logout Executing")

###################################################################################################
# in selenium fixture is like decorator

import pytest


# @pytest.fixture()
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# def test_login(greet):
#     print("Login executing")
#
# def test_logout(greet):
#     print("Logout Executing")

###################################################################################################
#
# @pytest.fixture()
# def greet():
#     print("Hello India")
#     yield
#
# def test_country(greet):
#     print("My pride")
#
# def test_reg():
#     print("Need details")
#
# def test_state(greet):
#     print("My state is Karnataka")

###################################################################################################

#autouse=True  --> fixture applies to all the test functions
#
# @pytest.fixture(autouse=True)
# def greet():
#     print("Good Morning")
#     yield
#
# def test_login():
#     print("Login Executing")
#
# def test_signup():
#     print("Signup Executing")
#
# def test_logout():
#     print("Logout Executing")
###################################################################################################
#with setup and teardown

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# def test_login():
#     print("Login executing")
#
# def test_logout():
#     print("Logout Executing")
#################################################################################################
# with 2 fixtures

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# @pytest.fixture(autouse=True)
# def display():
#     print("Hi ALl")
#     yield
#     print("Bye All")
#
# def test_login():
#     print("Login executing")
#
# def test_logout():
#     print("Logout Executing")
#################################################################################################
#based on class
#
# @pytest.fixture()
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self,greet):
#         print("Login Executing")
#
#     def test_signup(self,greet):
#         print("signup Executing")
#
#     def test_logout(self,greet):
#         print("Logout Executing")
#################################################################################################

@pytest.fixture(autouse=True)
def greet():
    print("Good Morning")
    yield
    print("Good Evening")

class TestSample:

    def test_login(self):
        print("Login executing")

    def test_signup(self):
        print("signup Executing")

    def test_logout(self):
        print("Logout Executing")
#################################################################################################
#
# @pytest.fixture(autouse=True, scope="class")
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_signup(self):
#         print("signup Executing")
#
#     def test_logout(self):
#         print("Logout Executing")

##################################################################################################
#
# @pytest.fixture(autouse=True, scope="class")
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_logout(self):
#         print("Logout Executing")
#
# class TestDisplay:
#
#     def test_gmail(self):
#         print("Gmail Executing")
#
#     def test_yahoo(self):
#         print("Yahoo Executing")

#################################################################################################

# @pytest.fixture(autouse=True,scope="class")
#
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_logout(self):
#         print("Logout Executing")
#
# class TestDisplay:
#
#     def test_gmail(self,greet):
#         print("Gmail Executing")
#
#     def test_yahoo(self,greet):
#         print("Yahoo Executing")

###############################################################################################
# @pytest.fixture(autouse=True,scope="module")
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_logout(self):
#         print("Logout Executing")
#
# class TestDisplay:
#
#     def test_gmail(self):
#         print("Gmail Executing")
#
#     def test_yahoo(self):
#         print("Yahoo Executing")
###########################################################################################
#practice code for all different combinations

#@pytest.fixture(autouse=True,scope="class")
#
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
# class TestSample:
#
#     def test_login(self):
#         print("Login executing")
#
#     def test_logout(self):
#         print("Logout Executing")
#
# class TestDisplay:
#
#     def test_gmail(self,greet):
#         print("Gmail Executing")
#
#     def test_yahoo(self,greet):
#         print("Yahoo Executing")
###########################################################################################

# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# @pytest.fixture(scope='class')
# def setup():
#     driver = webdriver.Chrome(opts)
#     driver.get("https://demowebshop.tricentis.com/")
#     time.sleep(2)
#     yield driver
#     driver.close()
#
#
# class TestRegister:
#
#     def test_reg(self,setup):
#         setup.find_element('xpath', '//a[text()="Register"]').click()
#         time.sleep(1)
#
#     def test_gender_btn(self,setup):
#         setup.find_element('id', 'gender-female').click()
#
#     def test_fname(self,setup):
#         setup.find_element('id', 'FirstName').send_keys('Pooja')
#
#     def test_lname(self,setup):
#         setup.find_element('id', 'LastName').send_keys('Mane')
#
#     def test_reg_email(self,setup):
#         setup.find_element('id', 'Email').send_keys('pooja@gmail.com')
#
#     def test_reg_pwd(self,setup):
#         setup.find_element('id', 'Password').send_keys('pooja@12345')
#
#     def test_confirm_pwd(self,setup):
#         setup.find_element('id', 'ConfirmPassword').send_keys('pooja@12345')
#         time.sleep(2)
#
#
# class TestLogin:
#
#     def test_login(self,setup):
#         setup.find_element('xpath', '//a[text()="Log in"]').click()
#         time.sleep(1)
#
#     def test_login_email(self,setup):
#         setup.find_element('id', 'Email').send_keys('pooja@gmail.com')
#
#     def test_login_pwd(self,setup):
#         setup.find_element('id', 'Password').send_keys('pooja@12345')




















