#Simple Alert
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://testautomationpractice.blogspot.com/")
#
# driver.find_element('xpath','//button[text()="Simple Alert"]').click()
# alert_obj = driver.switch_to.alert
#
# time.sleep(2)
# alert_obj.accept()
#
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Simple Alert"]').click()
# alert_obj.dismiss()
##############################################################################################
#Confirmation Alert
import time

# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://testautomationpractice.blogspot.com/")
#
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
# alert_obj=driver.switch_to.alert
# time.sleep(2)
#
# alert_obj.accept()
# msg_accept= driver.find_element('xpath','//p[@id="demo"]')
# print(msg_accept.text)
#
# time.sleep(2)
#
# driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
# alert_obj.dismiss()
# msg_dismiss= driver.find_element('xpath','//p[@id="demo"]')
# print(msg_dismiss.text)
#################################################################################################
#Prompt Alert

# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://testautomationpractice.blogspot.com/")
#
# driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
#
# alert_obj=driver.switch_to.alert
#
# alert_obj.send_keys("Nivedini")
# alert_obj.accept()
#
# msg=driver.find_element('xpath','//p[@id="demo"]')
# print(msg.text)
#
# driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
# alert_obj.send_keys("Shiny")
# alert_obj.dismiss()
# msg1=driver.find_element('xpath','//p[@id="demo"]')
# print(msg1.text)
################################################################################################
#Authentication pop-up

# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
###################################################################################################
#Push Notification
# for Chrome
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# opts.add_argument("--disable-notifications")
#
# driver=webdriver.Chrome(opts)
#
# time.sleep(2)
# driver.get("https://www.irctc.co.in/nget/train-search")
#
# time.sleep(2)
# driver.find_element('xpath','//button[text()="OK"]').click()
#####################################################################################################################

#for Firefox

# from selenium import webdriver
#
# opts=webdriver.FirefoxOptions()
# opts.set_preference("dom.webnotifications.enabled",False)
# opts.set_preference("dom.push.enabled",False)
#
# driver=webdriver.Firefox(opts)
#
# time.sleep(2)
# driver.get("https://www.irctc.co.in/nget/train-search")
#
# time.sleep(2)
# driver.find_element('xpath','//button[text()="OK"]').click()
####################################################################################################################
#Edge (not executed in my system edge driver configuration issue)

# from selenium import webdriver
#
# opts=webdriver.EdgeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--disabled-notifications")
#
# driver=webdriver.Edge(opts)
#
# time.sleep(2)
# driver.get("https://www.irctc.co.in/nget/train-search")
#
# time.sleep(2)
# driver.find_element('xpath','//button[text()="OK"]').click()
#####################################################################################################################

# Confirmation Alert ( created a function for common instructions)

from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver=webdriver.Chrome(opts)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
time.sleep(2)

def handle_alert(userinput):
    alert_obj = driver.switch_to.alert
    if userinput=="accept":
        alert_obj.accept()
        msg_a=driver.find_element('xpath','//p[@id="demo"]')
        print(msg_a.text)
    elif userinput=="dismiss":
        alert_obj.dismiss()
        msg_b = driver.find_element('xpath', '//p[@id="demo"]')
        print(msg_b.text)


handle_alert("accept")
time.sleep(2)

driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
time.sleep(2)
handle_alert("dismiss")















