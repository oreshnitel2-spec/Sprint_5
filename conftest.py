from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import pytest
import locators
from data import login_data

@pytest.fixture
def login_user(driver_chrome):
    driver = driver_chrome
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(By.XPATH, locators.MAIN_LOGIN_BUTTON).click()
    driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(login_data.USER_LOGIN)
    driver.find_element(By.XPATH, locators.PASSWORD_INPUT_LOGIN).send_keys(login_data.USER_PASSWORD)
    driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
    yield driver

@pytest.fixture
def driver_chrome():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()