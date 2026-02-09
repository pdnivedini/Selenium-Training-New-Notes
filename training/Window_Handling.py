#Window handle
#Ex 1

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
# parent_handle = driver.current_window_handle
#
# driver.find_element('xpath','//a[text()="YouTube"]').click()
# time.sleep(2)
#
# handles= driver.window_handles
#
# for handle in handles:
#     driver.switch_to.window(handle)
#     if "youtube" in driver.current_url:
#         driver.find_element('xpath','//input[@name="search_query"]').send_keys("selenium classes")
#         time.sleep(2)
#
# driver.switch_to.window(parent_handle)
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Google+"]').click()
#
# handles1=driver.window_handles
#
# for handle in handles1:
#     driver.switch_to.window(handle)
#     if "googleblog" in driver.current_url:
#         driver.find_element('xpath','//input[@class="header__search"]').send_keys("iphones")
########################################################################################################
#EX 2:

import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)

ac_obj=ActionChains(driver)

driver.get("https://www.myntra.com/")
time.sleep(2)

parent_handle=driver.current_window_handle

home_ele = driver.find_element('xpath','//a[text()="Home"]')
ac_obj.move_to_element(home_ele).perform()

driver.find_element('xpath', '//a[text()="Festive Decor"]').click()
time.sleep(2)

driver.find_element('xpath','//img[@class="img-responsive"]').click()
time.sleep(2)

handles=driver.window_handles
print(handles)

for handle in handles:
    if "nestasia" in driver.current_url:
        driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()
        time.sleep(2)

driver.switch_to.window(parent_handle)
driver.find_element('xpath','(//img[@class="img-responsive"])[2]').click()
time.sleep(2)

handles2=driver.window_handles

for handle in handles2:
    if "backdropon" in driver.current_url:
        driver.find_element('xpath','//div[text()="ADD TO BAG"]').click()

time.sleep(3)








