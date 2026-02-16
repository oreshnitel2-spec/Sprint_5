from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators

class TestAccountNavigation:

    def test_go_to_personal_cabinet_from_header_successful(self, login_user):
        driver = login_user
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.PROFILE_BUTTON)))
        assert "/account/profile" in driver.current_url

    def test_go_to_constructor_from_personal_cabinet_successful(self, login_user):
        driver = login_user
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.PROFILE_BUTTON)))
        driver.find_element(By.XPATH, locators.CONSTRUCTOR_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()

    def test_go_to_constructor_by_logo_from_personal_cabinet_successful(self, login_user):
        driver = login_user
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.PROFILE_BUTTON)))
        driver.find_element(By.XPATH, locators.LOGO_BUTTON).click()
        order_button = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.ORDER_SUBMIT_BUTTON)))
        assert order_button.is_displayed()

    def test_logout_from_personal_cabinet_successful(self, login_user):
        driver = login_user
        driver.find_element(By.XPATH, locators.PERSONAL_CABINET).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.PROFILE_BUTTON)))
        driver.find_element(By.XPATH, locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.LOGIN_SUBMIT_BUTTON)))
        assert "/login" in driver.current_url