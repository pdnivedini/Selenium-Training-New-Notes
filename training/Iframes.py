# #Ex 1
# import time
#
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.implicitly_wait(10)
# ac_obj=ActionChains(driver)
#
# driver.get("https://www.linkedin.com")
# time.sleep(2)
#
# frame1 = driver.find_element('xpath','//iframe[@title="Sign in with Google Button"]')
# driver.switch_to.frame(frame1)
#
# driver.find_element('xpath','//span[text()="Continue with Google"]').click()
# #driver.find_element('xpath','//input[@name="identifier"]').send_keys("nivedini@gmail.com")
# driver.switch_to.parent_frame()
#
# ele=driver.find_element('xpath',"//h2[contains(text(),'Join your colleagues')]")
# ac_obj.scroll_to_element(ele).perform()
#
# frame2=driver.find_element('xpath','//iframe[@title="Gayatri Iyer: In it to chase my dream | #InItTogether"]')
#
# driver.switch_to.frame(frame2)
# driver.find_element('xpath','//button[@title="Play"]').click()
#
# driver.switch_to.parent_frame()
##################################################################################################################

#Ex2

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)

driver.implicitly_wait(20)

driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\iframe.html')
driver.maximize_window()
time.sleep(2)

frame1 = driver.find_element('name','frame1')
driver.switch_to.frame(frame1)

driver.find_element('xpath','//input[@id="small-searchterms"]').send_keys("Laptop")
driver.find_element('xpath','//input[@type="submit"]').click()

driver.switch_to.parent_frame()

frame2 = driver.find_element('xpath','//iframe[@name="frame2"]')
driver.switch_to.frame(frame2)

driver.find_element('xpath','//input[@id="search_form"]').send_keys("vehicle insurance")

driver.switch_to.parent_frame()












