from Utilities.logUtil import Logger
import logging
from selenium.webdriver.common.by import By
from Utilities import configReader
from selenium import webdriver

log = Logger(__name__, logging.INFO)

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    #Click on the element
    def click_element(self, section, locator):
        if str(locator).endswith("_XPATH"):
            self.driver.find_element(By.XPATH,configReader.read_config(section=section, key=locator)).click()
        elif str(locator).endswith("_CSS"):
            self.driver.find_element(By.CSS_SELECTOR, configReader.read_config(section=section, key=locator)).click()
        elif str(locator).endswith("_ID"):
            self.driver.find_element(By.ID, configReader.read_config(section=section, key=locator)).click()
        elif str(locator).endswith("_NAME"):
            self.driver.find_element(By.CLASS_NAME, configReader.read_config(section=section, key=locator)).click()

        log.logger.info(f"Clicking on the Element: {str(locator)}")

    #Send keys to the element
    def send_keys_element(self, section, locator, text):
        if str(locator).endswith("_XPATH"):
            self.driver.find_element(By.XPATH,configReader.read_config(section=section, key=locator)).send_keys(text)
        elif str(locator).endswith("_CSS"):
            self.driver.find_element(By.CSS_SELECTOR, configReader.read_config(section=section, key=locator)).send_keys(text)
        elif str(locator).endswith("_ID"):
            self.driver.find_element(By.ID, configReader.read_config(section=section, key=locator)).send_keys(text)
        elif str(locator).endswith("_NAME"):
            self.driver.find_element(By.CLASS_NAME, configReader.read_config(section=section, key=locator)).send_keys(text)

        log.logger.info(f"Writing the '{text}' in the Element: {str(locator)}")




