import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import math
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.mark.parametrize('lesson_id', 
                            ['236895', 
                             '236896',
                             '236897',
                             '236898',
                             '236899',
                             '236903',
                             '236904',
                             '236905'])

def test_open_link(browser, lesson_id):
    link = f"https://stepik.org/lesson/{lesson_id}/step/1"
    browser.get(link)

    # Убираем implicitly_wait полностью!

    # Ждем кнопку "Войти" и кликаем
    login_btn = WebDriverWait(browser, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.navbar__auth_login"))
    )
    login_btn.click()

    # Ждем поле логина и вводим
    login_field = WebDriverWait(browser, 20).until(
        EC.visibility_of_element_located((By.NAME, "login"))
    )
    login_field.send_keys(os.getenv("STEPIK_LOGIN"))

    # Поле пароля
    pass_field = WebDriverWait(browser, 20).until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    pass_field.send_keys(os.getenv("STEPIK_PASSWORD"))

    # Кнопка отправки
    submit_btn = WebDriverWait(browser, 20).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
    )
    submit_btn.click()    

    time.sleep(5)

    # Ждем textarea и вводим ответ
    textarea = WebDriverWait(browser, 30).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "textarea.ember-text-area"))
    )

    is_disabled = textarea.get_attribute('disabled') is not None
    #!!time.sleep(10)

    if is_disabled:
        print('поле неактивно, нажмите Изменить решение')
        # activate_btn = WebDriverWait(browser, 20).until(
        #     EC.presence_of_element_located(
        #         (By.XPATH, "//button[contains(text(), 'Изменить решение') or contains(text(), 'Начать сначала')]"))
        # )

        activate_btn = WebDriverWait(browser, 20).until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, "div.attempt-wrapper.string > div > section > div > div.attempt-wrapper-buttons > button > span:nth-child(2)")
                    )
        )                

        activate_btn.click()

        time.sleep(5)
        # Находим textarea заново (на случай, если она обновилась)
        print('Поле обновилось! Мы видим чистое поле')
        textarea = WebDriverWait(browser, 30).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "textarea.ember-text-area"))
        )
        textarea.clear()
    
    # 6. Вводим ответ

    print('Поле пустое! можете вводить ответ')   
    answer = math.log(int(time.time()))
    textarea.send_keys(str(answer))
    #time.sleep(3)
    
    # 7. Отправляем ответ
    # send_result_button = WebDriverWait(browser, 20).until(
    #     EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Отправить на проверку')]"))
    # )
    send_result_button = WebDriverWait(browser, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.attempt-wrapper.string > div > section > div > div.attempt-wrapper-buttons > button"))
    )
    send_result_button.click()

    time.sleep(7)
    result_message = WebDriverWait(browser, 30).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'p.smart-hints__hint'))
        )
        
    print(result_message.text)
    assert result_message.text == 'Correct!'


    

    