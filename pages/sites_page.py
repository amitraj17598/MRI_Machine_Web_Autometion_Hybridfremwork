from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class SitesPage(BasePage):
    # --- LOCATORS ---
    sites_menu = (By.XPATH, "//span[normalize-space()='Sites']")
    add_site_btn = (By.XPATH, "//button[normalize-space()='Add Site']")
    customer_id_dropdown = (By.XPATH, "//div[@id='mui-component-select-customerId']")
    nexus_option = (By.XPATH, "//li[normalize-space()='nexus']")

    # Form Fields
    input_name = (By.XPATH, "/html/body/div[2]/div[3]/div/div/div/form/div/div[2]/div/input")
    input_country = (By.XPATH, "/html/body/div[2]/div[3]/div/div/div/form/div/div[3]/div/input")
    input_state = (By.XPATH, "/html/body/div[2]/div[3]/div/div/div/form/div/div[4]/div/input")
    input_city = (By.XPATH, "/html/body/div[2]/div[3]/div/div/div/form/div/div[5]/div/input")
    input_location = (By.XPATH, "/html/body/div[2]/div[3]/div/div/div/form/div/div[6]/div/input")

    create_btn = (By.XPATH, "//button[normalize-space()='Create']")
    update_btn = (By.XPATH, "//button[normalize-space()='Update']")
    delete_confirm_btn = (By.XPATH, "//button[normalize-space()='Delete']")

    # Search & Action Icons
    search_box = (By.XPATH, "/html/body/div/div/div[2]/main/div/div/div[2]/div[1]/div/div/input")
    edit_icon = (By.XPATH, "//tbody/tr[1]/td[7]/div[1]/button[1]")
    delete_icon = (By.XPATH, "//tbody/tr[1]/td[7]/div[1]/button[2]//*[name()='svg']")

    def __init__(self, driver):
        super().__init__(driver)

    def navigate_to_sites(self):
        self.click(self.sites_menu)
        time.sleep(3)

    # --- ADD SITE ---
    def add_site(self, name, country, state, city, loc):
        self.click(self.add_site_btn)
        self.click(self.customer_id_dropdown)
        self.click(self.nexus_option)
        self.send_keys(self.input_name, name)
        self.send_keys(self.input_country, country)
        self.send_keys(self.input_state, state)
        self.send_keys(self.input_city, city)
        self.send_keys(self.input_location, loc)
        time.sleep(2)
        self.click(self.create_btn)
        time.sleep(5)

    # --- UPDATE SITE ---
    def update_site(self, extra_val):
        self.click(self.edit_icon)
        self.send_keys(self.input_name, extra_val)
        self.click(self.update_btn)
        time.sleep(5)

    # --- DELETE SITE ---
    def delete_site(self, search_term):
        self.send_keys(self.search_box, search_term)
        time.sleep(3)
        self.click(self.delete_icon)
        time.sleep(3)
        self.click(self.delete_confirm_btn)
        time.sleep(5)