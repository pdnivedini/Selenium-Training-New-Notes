#tag name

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
# tagname=driver.find_element('class name','ico-login')
# print(tagname.tag_name)
#
# tagname2=driver.find_element('id','small-searchterms')
# print(tagname2.tag_name)
#---------------------------------------------------------------------------------------------------

#text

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
# txt1=driver.find_element('xpath','//span[@class="cart-label"]')
# print(txt1.text)
#
# txt2=driver.find_element('xpath','(//span[@class="cart-label"])[2]')
# print(txt2.text)
#----------------------------------------------------------------------------------------------

#get_attribute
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
# attr1=driver.find_element('xpath','//a[text()="Register"]')
# print(attr1.get_attribute("href"))
# print(attr1.get_attribute("class"))
#---------------------------------------------------------------------------------------------
#get_dom_attribute
#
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
# attr1=driver.find_element('xpath','//a[text()="Register"]')
# print(attr1.get_dom_attribute("href"))
# print(attr1.get_dom_attribute("class"))
# #--------------------------------------------------------------------------------------------------

# value_of_css_property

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
# vss1=driver.find_element('xpath','//a[@class="ico-register"]')
# print(vss1.value_of_css_property('color'))
# print(vss1.value_of_css_property("font"))
#
# vss2=driver.find_element('xpath','(//a[contains(text(),"Books")])[3]')
# print(vss2.value_of_css_property("display"))
# print(vss2.value_of_css_property("width"))
#------------------------------------------------------------------------------------------------

# aria_role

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
# role1=driver.find_element('id','small-searchterms')
# print(role1.aria_role)    #textbox
#
# role2=driver.find_element('xpath','//input[@type="submit"]')
# print(role2.aria_role)     #button
#
# role3=driver.find_element('xpath','(//a[contains(text(),"Books")])[3]')
# print(role3.aria_role)     #link