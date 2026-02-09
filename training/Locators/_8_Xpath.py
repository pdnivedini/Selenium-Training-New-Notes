#1 absolute xpath

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)

# driver.get("https://www.saucedemo.com/")

# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').send_keys("standard_user")
# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input').send_keys("secret_sauce")
# driver.find_element('xpath','html/body/div/div/div[2]/div[1]/div/div/form/input').click()

#2
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get(r'D:\Nivedini\Q Spiders\Notes-Selenium\css_selector.html')
#
# driver.find_element('xpath','html/body/table/tbody/tr[2]/td/input[1]').send_keys("Nivedini")
# driver.find_element('xpath','html/body/table/tbody/tr[2]/td/input[2]').send_keys("PD")

## Relative xpath  by using attribute name and value
#CHECK IT
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.jiomart.com/")
# time.sleep(1)
# driver.find_element('xpath','//img[@alt="close icon"]').click()
# driver.find_element('xpath','//input[@placeholder="Enter your Pincode"]').send_keys("560076")
# time.sleep(3)
# driver.find_element('xpath','//button[@id="btn_pincode_submit"]').click()
# time.sleep(3)
# driver.find_element('xpath','//input[@id="autocomplete-0-input"]').send_keys("flowers")
# time.sleep(1)
# #driver.find_element('xpath','//span[@class="line-clamp"]').click
# driver.find_element('xpath','//span[text()="flowers"]').click()

#group indexing xpath

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.facebook.com/r.php?entry_point=login")
#
# driver.find_element('xpath','(//input[@type="text"])[1]').send_keys("Nivedini")
# driver.find_element('xpath','(//input[@type="text"])[2]').send_keys("PD")
#driver.find_element('xpath','(//input[@type="text"])[5]').send_keys("nivedini@gmail.com")

## Relative xpath  by using text()
#1
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.amazon.in/")
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Bestsellers"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Amazon Launchpad"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Fashion Accessories"]').click()

#2

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://www.flipkart.com/')
# time.sleep(2)
#
# driver.find_element('xpath','//span[text()="Mobiles & Tablets"]').click()
# time.sleep(2)
# driver.find_element(('xpath','(//span[text()="Become a Seller"])[1]')).click()
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Start Selling"]').click()
# time.sleep(2)

# Relative xpath using Contains()

#1
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://www.giva.co/')
# time.sleep(2)
#
# driver.find_element('xpath','//span[contains(text(),"Gold with Lab Diamonds")]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[contains(text(),"GIVA Gift Card")]').click()
# time.sleep(2)
# driver.find_element('xpath','//span[contains(text(),"Men in Silver")]').click()

#2

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
# driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').click()
# driver.find_element('xpath','(//a[contains(text(),"Computers")])[3]').click()
# driver.find_element('xpath','(//a[contains(text(),"Gift Cards")])[3]').click()

#3
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.purplle.com/")
# time.sleep(2)
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//a[contains(text(),"OFFERS")]').click()
# time.sleep(2)
# driver.find_element('xpath','(//a[contains(text(),"NEW")])[2]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[contains(text(),"ELITE OFFERS")]').click()

## Dependent and independent xpath
#1 click on Ruby checkbox

import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)

driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html')
time.sleep(2)
driver.find_element('xpath','//td[text()="Ruby"]/..//input[@name="download"]').click()

#2 to click on download for windows os

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Locators\demo.html')
# time.sleep(2)
# #driver.find_element('xpath','//td[text()="Windows"]/..//a[text()="Download"]').click()
# driver.find_element('xpath','//td[text()="Linux"]/..//a[text()="Download"]').click()

#3 - to click on python 3.13 version release note

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.python.org/")
# time.sleep(2)
#
# driver.find_element('xpath','//a[text()="Downloads"]').click()
# time.sleep(3)
#
# driver.find_element('xpath','//a[text()="Python 3.13.8"]/../..//a[text()="Release notes"]').click()

#4   wap to print the buy-price and sell-price of gold in https://www.iforex.in/tools/live-rates

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://www.iforex.in/tools/live-rates')
# time.sleep(2)
#
# driver.find_element('xpath','//div[@id="ai-chat-close"]').click()
# time.sleep(3)
#
# sellprice=driver.find_element('xpath','(//div[text()="Bitcoin"]/../..//span)[2]')
# time.sleep(1)
# print("The Bitcoin sell price is: ", sellprice.text)
#
# buyprice=driver.find_element('xpath','(//div[text()="Bitcoin"]/../..//span)[3]')
# print("The Bitcoin's buy price is: ", buyprice.text)

#5  wap to print the price of MRF in https://in.tradingview.com/
##########check it

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get('https://in.tradingview.com/')
# time.sleep(2)
#
# driver.find_element('xpath','//span[text()="Search"]').click()
# time.sleep(2)
# driver.find_element('xpath','//input[@type="search"]').send_keys("mrf"
# time.sleep(2)
# driver.find_element('xpath','(//button[@aria-label="Search"])[3]').click()
# time.sleep(2)

# parent --> child

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
# time.sleep(2)
# driver.find_element('xpath','//div[@class="block block-category-navigation"]//a[contains(text(),"Books")]').click()

# child to parent
#
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# #driver.get("https://demowebshop.tricentis.com/")
# driver.get("https://www.instagram.com/")
# time.sleep(2)
#
# #driver.find_element('link text','Log in').click()
# driver.find_element('xpath','')