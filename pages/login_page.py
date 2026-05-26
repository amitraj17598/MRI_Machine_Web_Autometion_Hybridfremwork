from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Locators
    email_input = (By.XPATH, "//input[@placeholder='Enter your email']")
    password_input = (By.XPATH, "//input[@placeholder='Enter password']")
    sign_in_btn = (By.XPATH, "//button[normalize-space()='Sign In']")
    log_out_    = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/button[1]")

    # __init__ hata diya gaya hai, ye parent se driver apne aap lega

    def login(self, email, password):
        self.send_keys(self.email_input, email)
        self.send_keys(self.password_input, password)
        self.click(self.sign_in_btn)