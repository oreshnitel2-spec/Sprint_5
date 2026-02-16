from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators

class TestLogin:

    def test_login_from_main_button_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.MAIN_LOGIN_BUTTON).click()
        user_login = "bruntsev_michael_40_000@yandex.ru"
        user_password = "Pass@!"
        driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(user_login)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT_LOGIN).send_keys(user_password)
        driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()
        

    def test_login_from_personal_cabinet_button_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        user_login = "bruntsev_michael_40_000@yandex.ru"
        user_password = "Pass@!"
        driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(user_login)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT_LOGIN).send_keys(user_password)
        driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()
        

    def test_login_from_registration_form_button_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.MAIN_LOGIN_BUTTON).click()
        driver.find_element(By.XPATH, locators.REGISTER_BUTTON).click()
        driver.find_element(By.XPATH, locators.LOGIN_PAGE_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.LOGIN_SUBMIT_BUTTON)))
        user_login = "bruntsev_michael_40_000@yandex.ru"
        user_password = "Pass@!"
        driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(user_login)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT_LOGIN).send_keys(user_password)
        driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()
        

    def test_login_from_password_reset_form_button_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.MAIN_LOGIN_BUTTON).click()
        driver.find_element(By.XPATH, locators.FORGOT_PASSWORD_BUTTON).click()
        driver.find_element(By.XPATH, locators.LOGIN_BUTTON_RESET_PASSWORD).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.LOGIN_SUBMIT_BUTTON)))
        user_login = "bruntsev_michael_40_000@yandex.ru"
        user_password = "Pass@!"
        driver.find_element(By.XPATH, locators.EMAIL_INPUT_LOGIN).send_keys(user_login)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT_LOGIN).send_keys(user_password)
        driver.find_element(By.XPATH, locators.LOGIN_SUBMIT_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()
        