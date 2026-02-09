#time.sleep()
import time

# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\loading.html')
# time.sleep(20)
#
# driver.find_element('xpath','//input[@name="fname"]').send_keys('Nihar')
# driver.find_element('xpath','//input[@name="lname"]').send_keys('NR')
##################################################################################################

#implicit_wait()

# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
# driver.implicitly_wait(30)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\loading.html')
#
# driver.find_element('xpath','//input[@name="fname"]').send_keys('Nihar')
# time.sleep(1)     # to make sure data is entered, else selenium execution is very fast - difficult to see the process
# driver.find_element('xpath','//input[@name="lname"]').send_keys('NR')
#
# time.sleep(1)
# driver.close()
#################################################################################################

#Explicit_wait()
#1

# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# wait=WebDriverWait(driver,30)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\loading.html')
#
# wait.until(expected_conditions.visibility_of_element_located(('xpath','//input[@name="fname"]')))
#
# driver.find_element('xpath','//input[@name="fname"]').send_keys("Nihar")
# time.sleep(1)
# driver.find_element('name','lname').send_keys("NR")
################################################################################################################
#2

# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# wait=WebDriverWait(driver,10)
#
# driver.get("https://www.saucedemo.com/")
#
# driver.find_element('id','user-name').send_keys("standard_user")
# driver.find_element('id','password').send_keys("secret_sauce")
# driver.find_element('id','login-button').click()
#
# try:
#     wait.until(EC.visibility_of_element_located(("xpath",'//span[text()="Products"]')))
#   #  wait.until(expected_conditions.visibility_of_element_located(("xpath", '//span[text()="Products"]')))
#
#     print("Login successful")
# except:
#     print("Login unsuccessful")
##################################################################################################################
#3

# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)
#
# wait = WebDriverWait(driver,20)
#
# driver.get("https://www.saucedemo.com/")
#
# driver.find_element('id','user-name').send_keys("standard_user")
# driver.find_element('id','password').send_keys("secret_sauce")
# driver.find_element('id','login-button').click()
#
# try:
#     wait.until(EC.url_contains("inventory"))
#     print("Login Successful")
# except:
#     print("Login Unsuccessful")
###############################################################################################################
#4
#using time.sleep()

# import time
# from selenium import webdriver

# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)

# driver.get(r"file:///C:/Users/user/PycharmProjects/Selenium_Training/pythonProject/training/Files/progressbar.html")
# time.sleep(2)
#
# driver.find_element("xpath",'//button[text()="Click Me"]').click()
#
# time.sleep(50)
# driver.find_element("xpath",'//button[text()="Click Me"]').click()
##################################################################################################
#5
#implicit_wait()

# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver = webdriver.Chrome(opts)
#
# driver.implicitly_wait(50)
#
# driver.get(r'file:///C:/Users/user/PycharmProjects/Selenium_Training/pythonProject/training/Files/progressbar.html')
#
# driver.find_element("xpath",'//button[text()="Click Me"]').click()
# driver.find_element('xpath','//div[text()="100%"]')
# time.sleep(2)
# driver.find_element("xpath",'//button[text()="Click Me"]').click()
#################################################################################################################
#6
#Explicit_wait

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

wait=WebDriverWait(driver,50)

driver.get(r'file:///C:/Users/user/PycharmProjects/Selenium_Training/pythonProject/training/Files/progressbar.html')
time.sleep(2)

driver.find_element("xpath",'//button[text()="Click Me"]').click()

wait.until(EC.visibility_of_element_located(('xpath','//div[text()="100%"]')))
time.sleep(2)
driver.find_element("xpath",'//button[text()="Click Me"]').click()


























