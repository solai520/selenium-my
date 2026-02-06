import time
from selenium import webdriver

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver = webdriver.Chrome(opts)
driver.get('https://www.instagram.com/')
time.sleep(5)
driver.find_element('XPATH','//input[@name="username"]').send_keys("solaialagu")
time.sleep(3)
driver.find_element('XPATH','//input[@name="password"]').send_keys("Alagammai789")
time.sleep(3)
#
# driver.get('https://www.myntra.com/')
# driver.find_element('link text','Home').click()
# driver.find_element('link text','Men').click()
