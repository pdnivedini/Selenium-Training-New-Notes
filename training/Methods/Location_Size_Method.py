import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://demowebshop.tricentis.com/register")
time.sleep(2)

reg_btn=driver.find_element('id','register-button')

print(reg_btn.location)
print(reg_btn.size)
print(reg_btn.rect)