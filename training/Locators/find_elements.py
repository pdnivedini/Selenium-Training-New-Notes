# #1
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://demowebshop.tricentis.com/")
#
# list_category=driver.find_elements('xpath','//div[@class="block block-category-navigation"]//a')
#
# for category in list_category:
#     print(category.text)

###############################################################################################

#2
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.facebook.com/")
#
# signup_elements=driver.find_elements('xpath','//ul[@class="uiList pageFooterLinkList _509- _4ki _703 _6-i"]//a')
#
# for ele in signup_elements:
#     print(ele.text)

###############################################################################################

#3 flipkart

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.flipkart.com/")
#
# driver.find_element('xpath','//input[@class="lNPl8b"]').send_keys("adidas shoes")
# driver.find_element('xpath','//button[@class="kV1UjG"]').click()
#
# adidas_item=driver.find_elements('xpath','//div[@class="p0C73x"]//a')
#
# for item in adidas_item:
#     print(item.text)

#4 assignment qn-1 wap to print the shoe name and shoe price of adidas original shoes in myntra
#(pytest_opencart.com)

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.ajio.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element('xpath','//input[@aria-label="Search pytest_opencart"]').send_keys("adidas shoes")
# time.sleep(3)
# #driver.find_element('xpath','//span[text()="Adidas Shoes For Men"]').click()
# driver.find_element('xpath','//button[@aria-label="search"]').click()
# time.sleep(2)
#
# prod_name=driver.find_elements('xpath','//div[@class="nameCls"]')
# shoe_price=driver.find_elements('xpath','//div[@class="contentHolder"]//div[3]')
# for ele,price in zip(prod_name,shoe_price):
#         print(ele.text)
#         print(price.text)
#
#################################################################################################

#4 assignment qn-2 wap to print the colors available for adidas original shoes in https://www.myntra.com/
#(flipkart.com)

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element('xpath','//input[@title="Search for Products, Brands and More"]').send_keys("kurta")
# driver.find_element('xpath','//button[@type="submit"]').click()
# driver.find_element('xpath','//div[text()="Color"]').click()
# driver.find_element('xpath','//span[contains(text(),"MORE")]').click()
# all_colors=driver.find_elements('xpath','//div[@class="buvtMR"]')
# #//div[@class="OjMtYi"]//div[@class="buvtMR"]
# for ele in all_colors:
#     print(ele.text)
#
# time.sleep(2)
# driver.close()

################################################################################################
#5 assignment qn-3 wap to fetch all the recommended movies in https://in.bookmyshow.com/
#(bookmyshow.com)

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://in.bookmyshow.com/")
# driver.maximize_window()
# time.sleep(3)
#
# movie_1=driver.find_elements('xpath','//div[@class="sc-7o7nez-0 lkwOqB"]')
# driver.find_element('xpath','//div[@class="sc-lnhrs7-9 djvlvn"]').click()
# time.sleep(3)
# movie_2=driver.find_elements('xpath','//div[@class="sc-7o7nez-0 lkwOqB"]')
# movie = movie_1+movie_2
# #print(movie)
#
# for ele in movie:
#     print(ele.text)
#
# time.sleep(2)
# driver.close()
#########################################################################################
#5 assignment qn-4  (zomato.com)

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
#
# driver.get("https://www.zomato.com/bangalore/delivery")
# driver.maximize_window()
# time.sleep(3)
#
# driver.find_element('xpath','//input[@placeholder="Search for restaurant, cuisine or a dish"]').send_keys("pizza")
# time.sleep(2)
# driver.find_element('xpath','//input[@placeholder="Search for restaurant, cuisine or a dish"]').click()
# time.sleep(2)
# #autosuggestion not displaying while automation
# driver.find_element('xpath','//p[text()="Pizza - Delivery"]').click()
# time.sleep(2)
# driver.find_element('xpath','''//h4[text()="Domino's Pizza"]''').click()
#
# #pizza_menu=driver.find_elements('xpath','//div[@class="sc-fIFmRA iiEmjU"]//h4')
# pizza_names=driver.find_elements('xpath','//h4[@class="sc-fErtRk cvOOye"]')
#
# for ele in pizza_names:
#     print(ele.text)