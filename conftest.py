from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import pytest

@pytest.fixture
def login_user():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(By.XPATH, "//a[@href='/account']").click()
    user_login = "bruntsev_michael_40_000@yandex.ru"
    user_password = "Pass@!"
    driver.find_element(By.XPATH, "(//input[@name='name'])").send_keys(user_login)
    driver.find_element(By.NAME, "Пароль").send_keys(user_password)
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
    yield driver
    driver.quit()

@pytest.fixture
def driver_chrome():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()