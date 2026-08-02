from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import traceback
from selenium.webdriver.common.by import By
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

try:
    ans = []
    driver = webdriver.Chrome()
    driver.get("https://www.scrapethissite.com/pages/ajax-javascript/")
    print(driver.title)
    buttons = driver.find_elements(By.CLASS_NAME, "year-link")
    for button in buttons:
        button.click()
        WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.ID, "loading"))
        )
        table = driver.find_element(By.ID, "table-body")
        rows = table.find_elements(By.CLASS_NAME, "film")
        for row in rows:
            mp = {}
            mp['year'] = button.text
            tds = row.find_elements(By.TAG_NAME, "td")

            for td in tds:
                class_name = td.get_attribute("class")
                if class_name == 'film-best-picture':
                    child = td.find_elements(By.CSS_SELECTOR, ".glyphicon.glyphicon-flag")
                    value = len(child) > 0
                else:
                    value = td.text
                mp[class_name] = value
                print(class_name, ":", value)
            ans.append(mp)
    print(ans)
    driver.quit()
except Exception:
    traceback.print_exc()