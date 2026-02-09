
from selenium import webdriver

#initializing chrome browser
#as chrome browser is closing automatically, the below setting should be done not to close automatically

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)

#launch the application (remove it later)
driver.get('https://www.myntra.com/')

#intializing firefox browser
#from selenium import webdriver
#f_driver=webdriver.Firefox()
#time.sleep(20)

