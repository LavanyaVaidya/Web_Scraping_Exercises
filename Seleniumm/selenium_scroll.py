from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/infinite_scroll?utm_source=chatgpt.com')

print(driver.title)

while len(driver.find_elements(By.CLASS_NAME, "jscroll-added")) < 10:
    driver.execute_script("window.scrollBy(0, 1000);")

paragraphs = driver.find_elements(By.CLASS_NAME, "jscroll-added")
ans = []
for para in paragraphs:
    ans.append(para.text)

print(ans, " ", len(ans))