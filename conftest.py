from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import pytest
import locators

@pytest.fixture
def login_user(driver_chrome):
    driver = driver_chrome
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(By.XPATH, locators.MAIN_LOGIN_BUTTON).click()
    user_login = "bruntsev_michael_40_000@yandex.ru"
    user_password = "Pass@!"
    driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(user_login)
    driver.find_element(By.NAME, locators.PASSWORD_INPUT_LOGIN).send_keys(user_password)
    driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
    yield driver

@pytest.fixture
def driver_chrome():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()