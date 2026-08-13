from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/explicit_wait2.html')

    price = WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, 'price'), "$100")
    )
    
    browser.find_element(By.CSS_SELECTOR, 'button.btn').click()

    x_element = browser.find_element(By.CSS_SELECTOR, 'span#input_value')
    x = x_element.text
    y = calc(x)

    #записываем ответ
    answer = browser.find_element(By.CSS_SELECTOR, 'input#answer')
    answer.send_keys(y)

    browser.find_element(By.XPATH, './/button[text() = "Submit"]').click()

finally:
    time.sleep(10)
    browser.quit()
