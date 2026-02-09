import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver = webdriver.Chrome(opts)

ac_obj = ActionChains(driver)

ac_obj.context_click(ele).move_by_offset(100,0).release().perform()



ac_obj.click_and_hold(slider).move_by_offset(-100,0).release().perform()