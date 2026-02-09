import time

from selenium import webdriver

opt=webdriver.ChromeOptions()
opt.add_experimental_option("detach",True)
driver=webdriver.Chrome(opt)

# launch the application by providing url
driver.get('https://www.myntra.com/')
time.sleep(3)

#maximize the window
driver.maximize_window()
time.sleep(2)

#minimize the window
#driver.minimize_window()

#click on back button
#driver.back()
#time.sleep(2)

#click on forward button
#driver.forward()
#time.sleep(2)

#refresh the page
#driver.refresh()
#time.sleep(2)

# print(driver.current_url)

# print(driver.title)

# print(driver.name)

#driver.save_screenshot('myntra_homepage.png')
driver.save_screenshot(r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\Screenshots\HomePage_Myntra.jpg')
#click on close button
#driver.close()
