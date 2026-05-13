from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    username_name = "username"
    password_name = "password"
    login_button_xpath = "//button[@type='submit']"

    # Enter username
    def enter_username(self, username):

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.NAME, self.username_name))
        ).send_keys(username)

    # Enter password
    def enter_password(self, password):

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.NAME, self.password_name))
        ).send_keys(password)

    # Click login button
    def click_login(self):

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.login_button_xpath))
        ).click()