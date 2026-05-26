
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class DevicePage(BasePage):

    # ================================================================
    # LOCATORS — sabhi ek jagah
    # ================================================================
    device_menu        = (By.XPATH, "//span[contains(text(),'Device')]")
    add_device_btn     = (By.XPATH, "//button[contains(text(),'Add Device')]")
    device_name        = (By.NAME,  "name")
    device_no          = (By.NAME,  "deviceNo")
    imei_no            = (By.NAME,  "imeiNo")
    mac_id_input       = (By.XPATH, "//*[contains(text(),'MAC ID')]/ancestor::div[contains(@class,'MuiFormControl-root')]//input")
    search_input       = (By.XPATH, "//input[@placeholder='Search devices...']")

    # Buttons
    submit_btn         = (By.XPATH, "//button[@type='submit']")
    confirm_delete_btn = (By.XPATH, "//button[@type='button' and text()='Delete']")
    edit_btn           = (By.XPATH, "//button[@aria-label='Edit']")        # ✅ confirmed
    delete_btn         = (By.XPATH, "//tbody/tr[1]/td[6]/div[1]/button[2]")

    # Dropdowns
    site_dropdown      = (By.ID, "mui-component-select-siteId")
    topic_dropdown     = (By.ID, "mui-component-select-topicId")
    template_input     = (By.XPATH, "//input[@placeholder='Choose templates...']")

    # ================================================================
    # METHODS
    # ================================================================

    def navigate_to_device(self):
        self.click(self.device_menu)
        time.sleep(2)

    def search_device(self, name: str):
        print(f"🔍 Searching: {name}")
        s_field = self.driver.find_element(*self.search_input)
        s_field.click()
        s_field.send_keys(Keys.CONTROL + "a")
        s_field.send_keys(Keys.BACKSPACE)
        s_field.send_keys(name)
        time.sleep(3)

    def verify_device_exists(self, name: str) -> bool:
        """Table mein device exist karta hai ya nahi"""
        try:
            from selenium.webdriver.support import expected_conditions as EC
            self.wait.until(EC.presence_of_element_located(
                (By.XPATH, f"//td[normalize-space(text())='{name}']")
            ))
            return True
        except Exception:
            return False

    def verify_device_deleted(self, name: str) -> bool:
        """Device delete hua ya nahi"""
        try:
            from selenium.webdriver.support import expected_conditions as EC
            self.wait.until(EC.invisibility_of_element_located(
                (By.XPATH, f"//td[normalize-space(text())='{name}']")
            ))
            return True
        except Exception:
            elements = self.driver.find_elements(
                By.XPATH, f"//td[normalize-space(text())='{name}']"
            )
            return len(elements) == 0

    def create_device(self, name, d_no, imei, mac, site, topic, template):
        print(f"🚀 Creating device: {name}")
        self.click(self.add_device_btn)
        self.send_keys(self.device_name, name)
        self.send_keys(self.device_no,   d_no)
        self.send_keys(self.imei_no,     imei)

        mac_el = self.driver.find_element(*self.mac_id_input)
        mac_el.click()
        mac_el.send_keys(mac)

        self.click(self.site_dropdown)
        self.select_option_text(site)
        time.sleep(1)

        self.click(self.topic_dropdown)
        self.select_option_text(topic)
        time.sleep(1)

        temp_field = self.driver.find_element(*self.template_input)
        temp_field.click()
        temp_field.send_keys(template)
        time.sleep(2)

        self.click((By.XPATH, f"//li[contains(., '{template}')]"))
        temp_field.send_keys(Keys.ESCAPE)

        self.click(self.submit_btn)
        time.sleep(5)
        print(f"✅ Device created: {name}")

    def update_device_name(self, current_name: str, new_name: str):
        self.search_device(current_name)
        try:
            print("⚙️ Clicking Edit button...")
            # seedha .click() — aria-label='Edit' confirmed xpath
            self.driver.find_element(*self.edit_btn).click()
            time.sleep(3)

            n_field = self.driver.find_element(*self.device_name)
            n_field.send_keys(Keys.CONTROL + "a")
            n_field.send_keys(Keys.BACKSPACE)
            n_field.send_keys(new_name)

            self.driver.find_element(*self.submit_btn).click()
            print(f"✅ Update Successful: {current_name} → {new_name}")
            time.sleep(3)
        except Exception as e:
            print(f"❌ Update Error: {e}")
            raise

    def delete_device(self, device_name: str):
        self.search_device(device_name)
        try:
            self.driver.find_element(*self.delete_btn).click()
            time.sleep(2)
            self.click(self.confirm_delete_btn)
            print(f"🗑️ Deleted: {device_name}")
            time.sleep(3)
        except Exception as e:
            print(f"❌ Delete Error: {e}")
            raise

    def select_option_text(self, text: str):
        self.click((By.XPATH, f"//li[@role='option' and contains(., '{text}')]"))