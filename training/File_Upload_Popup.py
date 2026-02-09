#upload single file
# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# path=r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html'
#
# driver.find_element('xpath','//input[@id="singleFileInput"]').send_keys(path)
#####################################################################################################
# upload multiple files

# import time
# from selenium import webdriver
#
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
#
# driver=webdriver.Chrome(opts)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# f1=r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\demo.html'
# f2=r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\loading.html'
# f3=r'C:\Users\user\PycharmProjects\Selenium_Training\pythonProject\training\Files\progressbar.html'
#
# driver.find_element('xpath','//input[@id="multipleFilesInput"]').send_keys(f'{f1}\n{f2}\n{f3}')
###################################################################################################