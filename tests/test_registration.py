from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from helpers.generators import generate_random_email 
import locators
from data import login_data

class TestRegistration:

    def test_registration_with_correct_login_and_password_is_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        driver.find_element(By.XPATH, locators.REGISTER_BUTTON).click()
        test_email = generate_random_email()
        driver.find_element(By.XPATH, locators.NAME_INPUT).send_keys(login_data.USER_NAME)
        driver.find_element(By.XPATH, locators.EMAIL_INPUT).send_keys(test_email)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT).send_keys(login_data.USER_PASSWORD)
        login_button = driver.find_element(By.XPATH, locators.REGISTER_SUBMIT_BUTTON).click()
        login_title =WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.LOGIN_TITLE)))   
        assert login_title.is_displayed()
        

    def test_registration_with_corrcect_login_and_incorrect_password_is_unsuccessful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        driver.find_element(By.XPATH, locators.REGISTER_BUTTON).click()
        test_email = generate_random_email()
        driver.find_element(By.XPATH, locators.NAME_INPUT).send_keys(login_data.USER_NAME)
        driver.find_element(By.XPATH, locators.EMAIL_INPUT).send_keys(test_email)
        driver.find_element(By.XPATH, locators.PASSWORD_INPUT).send_keys(login_data.WRONG_PASSWORD)
        login_button = driver.find_element(By.XPATH, locators.REGISTER_SUBMIT_BUTTON).click()
        login_title = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.INCORRECT_PASSWORD_ERROR)))   
        assert login_title.is_displayed()
        
