from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver = webdriver.Chrome(opts)
driver.get("https://affiliate.flipkart.com/login")
driver.find_element("name","inputEmail").send_keys("solai@gmail.com")
driver.find_element("name","inputPassword").send_keys("Alagammai@123")
driver.find_element("class name","btn.btn-default").click()
'''time.sleep(3)
driver.minimize_window()
\

time.sleep(3)
driver.maximize_window()
time.sleep(3)
driver.refresh()
time.sleep(3)
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.save_screenshot("myntra_home_page.png")
time.sleep(3)
print(driver.current_url)
print(driver.title)
print(driver.name)
driver.close()'''



