

# letest verion

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class CustomerPage(BasePage):
    # ===== LOCATORS =====
    customer_menu = (By.XPATH, "/html/body/div/div/div[1]/div/div/ul/li[2]/div/div[2]/span")
    add_button = (By.XPATH, "/html/body/div/div/div[2]/main/div/div/div[1]/button")

    # Form
    dropdown = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[1]/div/div")
    dropdown_option = (By.XPATH, "/html/body/div[3]/div[3]/ul/li[1]")
    first_name = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[2]/div/input")
    last_name = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[3]/div/input")
    mobile = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[4]/div/input")
    email_field = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[5]/div/input")
    country = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[6]/div/input")
    state = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[7]/div/input")
    city = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[8]/div/input")
    pincode = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[9]/div/input")
    address = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[10]/div/input")
    password = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[11]/div/input")
    eye_button = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[1]/div[11]/div/div/button")
    submit_button = (By.XPATH, "/html/body/div[2]/div[3]/div/form/div[2]/button[2]")

    # Table & Actions
    search_input = (By.XPATH, "/html/body/div/div/div[2]/main/div/div/div[2]/div[1]/div/div/input")
    edit_first_row_btn = (By.XPATH, "//table//tbody/tr[1]//td[last()]//*[name()='svg'][1]")
    delete_first_row_btn = (By.XPATH, "//table//tbody/tr[1]//td[last()]//*[name()='svg'][2]")
    update_btn = (By.XPATH, "//button[normalize-space()='Update']")
    confirm_delete_btn = (By.XPATH, "//button[normalize-space()='Yes']")

    # ===== ACTIONS =====
    def navigate_to_customer(self):
        self.click(self.customer_menu)
        time.sleep(2)

    def add_customer(self, data):
        self.click(self.add_button)
        self.click(self.dropdown)
        self.click(self.dropdown_option)
        self.send_keys(self.first_name, data["first_name"])
        self.send_keys(self.last_name, data["last_name"])
        self.send_keys(self.mobile, data["mobile"])
        self.send_keys(self.email_field, data["email"])
        self.send_keys(self.country, data["country"])
        self.send_keys(self.state, data["state"])
        self.send_keys(self.city, data["city"])
        self.send_keys(self.pincode, data["pincode"])
        self.send_keys(self.address, data["address"])
        self.send_keys(self.password, data["password"])
        self.click(self.eye_button)
        self.click(self.submit_button)
        time.sleep(3)

    def update_customer(self, new_name):
        self.click(self.edit_first_row_btn)
        time.sleep(2)
        self.send_keys(self.first_name, new_name)
        self.click(self.update_btn)
        time.sleep(3)

    def delete_customer(self, name_to_search):
        self.send_keys(self.search_input, name_to_search)
        time.sleep(2)
        self.click(self.delete_first_row_btn)
        time.sleep(1)
        self.click(self.confirm_delete_btn)
        time.sleep(3)