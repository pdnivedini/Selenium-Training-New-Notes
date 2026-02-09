import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)
ac_obj=ActionChains(driver)

#Mouse hovering

# driver.get("https://www.ajio.com/")
# time.sleep(2)
#
# women=driver.find_element('xpath','//span[text()="WOMEN"]')
# ac_obj.move_to_element(women).perform()
# time.sleep(3)
#
# kids=driver.find_element('xpath','//span[text()="KIDS"]')
# ac_obj.move_to_element(kids).perform()
# time.sleep(3)
#
# home_kitchen=driver.find_element('xpath','//span[text()="Home & Kitchen"]')
# ac_obj.move_to_element(home_kitchen).perform()
######################################################################################################
# double click

# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# ele=driver.find_element('xpath','//button[text()="Copy Text"]')
# ac_obj.double_click(ele).perform()
# time.sleep(2)
# hw = driver.find_element('xpath','//input[@id="field2"]')
# print(hw.text)
######################################################################################################
# right click

# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# ele=driver.find_element('xpath','//h2[text()="Tabs"]')
# ac_obj.context_click(ele).perform()
######################################################################################################
#Scrolling

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(2)
#
# ele=driver.find_element('xpath','//div[text()="Get to Know Us"]')
# ac_obj.scroll_to_element(ele).perform()
###################################################################################################
# Scrolling using java script - execute_script

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(2)
#
# ele=driver.find_element('xpath','//div[text()="Get to Know Us"]')
# driver.execute_script("arguments[0].scrollIntoView();",ele)
###################################################################################################
# Scroll till the end of the application

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.END).perform()
# time.sleep(2)

# to go back to start of the page

# ac_obj.send_keys(Keys.HOME).perform()
# time.sleep(2)
###############################################################################################
# END and HOME using script

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
# time.sleep(2)
#
# # to go back to start of the page (Home)
#
# driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
###############################################################################################
#pagedown and pageup scrolling

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(2)






##################################################################################################
# Assignment-ANALYZE THE BELOW CODE
#1
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@name="firstname"]').send_keys('Harry')
# time.sleep(1)
#
# ac_obj.send_keys(Keys.TAB).perform()        ## The control will shift to the lastname
# time.sleep(1)
# ac_obj.send_keys('Potter').perform()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.BACKSPACE).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.BACKSPACE).perform()
################################################################################################
#2
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# fname = driver.find_element('xpath', '//input[@name="firstname"]')
# lname = driver.find_element('xpath', '//input[@name="lastname"]')
#
# fname.send_keys('Harry')
# time.sleep(2)
#
# fname.send_keys(Keys.CONTROL + 'a')         ## select the data
# fname.send_keys(Keys.CONTROL + 'c')         ## copy the data
#
# ac_obj.send_keys(Keys.TAB).perform()        ## switching the control to last name
# lname.send_keys(Keys.CONTROL + 'v')         ## paste the data
#####################################################################################################
#ctrl+a

driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)
ac_obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()
#####################################################################################################
# ctrl + backspace

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(2)
# ac_obj.key_down(Keys.CONTROL).send_keys(Keys.BACKSPACE).key_up(Keys.CONTROL).perform()
####################################################################################################
#shift

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('harry')
# time.sleep(2)
# ac_obj.key_down(Keys.SHIFT).send_keys('a').perform()
########################################################################################################
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(2)
# ac_obj.send_keys(Keys.TAB).perform()
# time.sleep(2)
# ac_obj.send_keys('harry@gmail.com').perform()








