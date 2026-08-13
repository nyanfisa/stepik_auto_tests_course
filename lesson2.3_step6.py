from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get('https://suninjuly.github.io/redirect_accept.html')

    browser.find_element(By.CSS_SELECTOR, 'button.btn').click()

    redirect_page = browser.window_handles[1]
    browser.switch_to.window(redirect_page)

    x_element = browser.find_element(By.CSS_SELECTOR, 'span#input_value')
    x = x_element.text
    y = calc(x)

    #записываем ответ
    answer = browser.find_element(By.CSS_SELECTOR, 'input#answer')
    answer.send_keys(y)

    button = browser.find_element(By.CSS_SELECTOR, 'button.btn')    
    button.click()
finally:
    time.sleep(10)
    browser.quit()    

