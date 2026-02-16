from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import pytest
import locators


class TestConstructor:


    def test_scroll_to_buns_section_successful(self, driver_chrome):
        driver = driver_chrome
        driver.find_element(By.XPATH, locators.SOUSES_BUTTON).click()
        driver.find_element(By.XPATH, locators.BUNS_BUTTON).click()
        section_title = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, locators.BUNS_TITLE)))
        assert section_title.is_displayed()

    @pytest.mark.parametrize("section_name", ["Соусы", "Начинки"])
    def test_scroll_to_section_successful(self, driver_chrome, section_name):
        driver = driver_chrome
        driver.find_element(By.XPATH, f"//span[text()='{section_name}']").click()
        section_title = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, f"//h2[text()='{section_name}']")))
        assert section_title.is_displayed()

    
    