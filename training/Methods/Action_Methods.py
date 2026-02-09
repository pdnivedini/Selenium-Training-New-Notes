#click() and sendkeys()

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
#
# driver.find_element('xpath','//a[@class="ico-register"]').click()  #link
# time.sleep(2)
# driver.find_element('id','gender-female').click()  #radio button
# time.sleep(2)
# driver.find_element('name','FirstName').send_keys("Nivedini")   #entering data
# time.sleep(2)
# driver.find_element('id','register-button').click()  #button
# time.sleep(2)
#-----------------------------------------------------------------------------------------
# submit()

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/register")
# time.sleep(2)
#
# driver.find_element('xpath','//input[@name="register-button"]').submit()
#-----------------------------------------------------------------------------------------
#clear()

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/register")
# time.sleep(2)
#
# driver.find_element('id','FirstName').send_keys("Nivedini")
# time.sleep(2)
# driver.find_element('id','FirstName').clear()
#--------------------------------------------------------------------------------------

