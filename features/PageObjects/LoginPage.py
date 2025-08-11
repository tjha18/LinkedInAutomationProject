from features.PageObjects.BasePage import BasePage
import time


class Login(BasePage):

     def __init__(self, driver):
         super().__init__(driver)

     def open_url(self, url):
         self.driver.get(url)
         #time.sleep(20)
         #self.click_element(section="login locator", locator="ms_login_XPATH")
         self.driver.maximize_window()

     def enter_email(self, email):
         self.send_keys_element(section="login locator", locator="email_ID", text=email)

     def enter_password(self, password):
         self.send_keys_element(section="login locator", locator="password_ID", text=password)

     def sign_in(self):
         self.click_element(section="login locator", locator="signin_XPATH")






