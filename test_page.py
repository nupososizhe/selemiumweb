from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def open_page():
    # путь к html файлу
    file_path = os.path.abspath("test.html")
    url = "file:///" + file_path.replace("\\", "/")

    driver = webdriver.Chrome()
    driver.get(url)
    return driver

def test_registration_form():
    driver = open_page()

    # ввод данных
    driver.find_element(By.ID, "username").send_keys("Ivan")
    driver.find_element(By.ID, "email").send_keys("ivan@test.com")
    driver.find_element(By.ID, "password").send_keys("12345678")

    # отправка формы
    driver.find_element(By.ID, "submit-btn").click()
    time.sleep(1)

    # проверка результата
    result = driver.find_element(By.ID, "form-result").text
    assert "Форма успешно отправлена" in result

    driver.quit()

def test_alert_button():
    driver = open_page()

    driver.find_element(By.ID, "show-alert-btn").click()
    alert = driver.switch_to.alert

    assert "стандартный JavaScript alert" in alert.text
    alert.accept()

    driver.quit()

def test_add_item():
    driver = open_page()

    driver.find_element(By.ID, "add-item-btn").click()
    time.sleep(0.5)

    items = driver.find_elements(By.CSS_SELECTOR, "#items li")
    assert len(items) == 3

    driver.quit()