from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from login_page import LoginPage
from excel_utils import *

file = "login_data.xlsx"


def test_login():

    driver = webdriver.Chrome()

    driver.maximize_window()

    rows = row_count(file, "Sheet1")

    for r in range(2, rows + 1):

        # Open login page every time
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        username = read_data(file, "Sheet1", r, 2)
        password = read_data(file, "Sheet1", r, 3)

        login = LoginPage(driver)

        # Enter username
        login.enter_username(username)

        # Enter password
        login.enter_password(password)

        # Click login
        login.click_login()

        try:

            # Check dashboard
            WebDriverWait(driver, 5).until(
                EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
            )

            print("LOGIN SUCCESS")

            write_data(file, "Sheet1", r, 4, "PASS")

        except:

            print("LOGIN FAILED")

            write_data(file, "Sheet1", r, 4, "FAIL")

        # Clear session
        driver.delete_all_cookies()

    driver.quit()