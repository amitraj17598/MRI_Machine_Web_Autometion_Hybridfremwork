import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class SensorPage(BasePage):

    # ================================================================
    # LOCATORS — sabhi ek jagah, sirf yahan change karo
    # ================================================================

    # Navigation
    NAV_MENU           = (By.XPATH, "(//div[@role='button'])[11]")

    # Buttons
    ADD_SENSOR_BTN     = (By.XPATH, "//button[normalize-space()='Add Sensor']")
    CREATE_BTN         = (By.XPATH, "//button[normalize-space()='Create']")
    UPDATE_BTN         = (By.XPATH, "//button[normalize-space()='Update']")
    DELETE_CONFIRM     = (By.XPATH, "//button[normalize-space()='Delete']")

    # Form Inputs
    NAME_INPUT         = (By.NAME, "name")
    DISPLAY_NAME_INPUT = (By.NAME, "displayName")
    DATA_KEY_INPUT     = (By.NAME, "dataKey")
    UNIT_INPUT         = (By.NAME, "unit")

    # Data Type Dropdown — original working xpath
    DATA_TYPE_DROPDOWN = (
        By.XPATH,
        "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]"
        "/form[1]/div[1]/div[5]/div[1]/div[1]"
    )

    # Search Input
    SEARCH_INPUT       = (
        By.XPATH,
        "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
        "/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]"
    )

    # Table
    TABLE_FIRST_ROW    = (By.XPATH, "//tbody/tr[1]")

    # Table Action Buttons — original working xpath
    EDIT_BTN           = (
        By.XPATH,
        "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
        "/div[2]/div[2]/div[1]/div[1]/table[1]/tbody[1]/tr[1]/td[6]"
        "/div[1]/*[name()='svg'][1]/*[name()='path'][1]"
    )
    DELETE_BTN         = (
        By.XPATH,
        "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
        "/div[2]/div[2]/div[1]/div[1]/table[1]/tbody[1]/tr[1]/td[6]"
        "/div[1]/*[name()='svg'][2]/*[name()='path'][1]"
    )

    # Dynamic Locators
    @staticmethod
    def data_type_option(data_type: str):
        return (By.XPATH, f"(//li[normalize-space()='{data_type}'])[1]")

    @staticmethod
    def sensor_name_in_table(name: str):
        return (By.XPATH, f"//*[normalize-space(text())='{name}']")

    # ================================================================
    # PRIVATE HELPER METHODS
    # ================================================================

    def _fill_input(self, locator, value):
        """Input field clear karke value bharo"""
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(str(value))

    def _search(self, name: str):
        """Search box clear karke name type karo + row confirm"""
        search = self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
        search.clear()
        time.sleep(0.3)
        search.send_keys(name)
        time.sleep(2)
        print(f"   🔍 Search: '{name}'")
        try:
            self.wait.until(EC.presence_of_element_located(self.TABLE_FIRST_ROW))
            print(f"   ✅ Table mein row mili")
        except Exception:
            print(f"   ⚠️ Table empty — '{name}' exist karta hai kya?")

    def _click_edit_btn(self):
        """Edit button — original working code jaisa seedha .click()"""
        self.wait.until(EC.presence_of_element_located(self.EDIT_BTN))
        time.sleep(0.5)
        self.driver.find_element(
            By.XPATH,
            "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
            "/div[2]/div[2]/div[1]/div[1]/table[1]/tbody[1]/tr[1]/td[6]"
            "/div[1]/*[name()='svg'][1]/*[name()='path'][1]"
        ).click()
        print("   ✅ Edit button clicked")

    def _click_delete_btn(self):
        """Delete button — original working code jaisa seedha .click()"""
        self.wait.until(EC.presence_of_element_located(self.DELETE_BTN))
        time.sleep(0.5)
        self.driver.find_element(
            By.XPATH,
            "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
            "/div[2]/div[2]/div[1]/div[1]/table[1]/tbody[1]/tr[1]/td[6]"
            "/div[1]/*[name()='svg'][2]/*[name()='path'][1]"
        ).click()
        print("   ✅ Delete button clicked")

    # ================================================================
    # PUBLIC PAGE ACTIONS
    # ================================================================

    def navigate_to_sensor(self):
        """Sensor page pe navigate karo"""
        menu = self.wait.until(EC.element_to_be_clickable(self.NAV_MENU))
        self.driver.execute_script("arguments[0].click();", menu)
        time.sleep(3)
        print("   ✅ Sensor page navigate kiya")

    def create_sensor(
        self,
        name        : str,
        display_name: str,
        data_key    : str,
        unit        : str,
        data_type   : str = "Number",
    ):
        """New sensor create karo"""
        # Add Sensor button
        add_btn = self.wait.until(EC.element_to_be_clickable(self.ADD_SENSOR_BTN))
        self.driver.execute_script("arguments[0].click();", add_btn)
        time.sleep(2)

        # Form fill — original code jaisa
        self._fill_input(self.NAME_INPUT,         name)
        self._fill_input(self.DISPLAY_NAME_INPUT, display_name)
        self._fill_input(self.DATA_KEY_INPUT,     data_key)
        self._fill_input(self.UNIT_INPUT,         unit)

        # Data Type dropdown — original working code jaisa seedha find + click
        self.driver.find_element(
            By.XPATH,
            "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]"
            "/form[1]/div[1]/div[5]/div[1]/div[1]"
        ).click()
        time.sleep(1)
        self.driver.find_element(
            By.XPATH, f"(//li[normalize-space()='{data_type}'])[1]"
        ).click()
        time.sleep(0.5)

        # Create submit
        create_btn = self.wait.until(EC.element_to_be_clickable(self.CREATE_BTN))
        self.driver.execute_script("arguments[0].click();", create_btn)
        time.sleep(5)
        print(f"   ✅ Sensor created: '{name}'")

    def search_sensor(self, name: str):
        """Name se sensor search karo"""
        self._search(name)

    def edit_sensor(self, current_name: str, new_name_suffix: str = "1") -> str:
        """
        1. current_name se search karo
        2. Edit button click karo
        3. Name field mein suffix append karo
        4. Update karo
        5. Search box clear → edited name se search karo
        Returns: edited sensor name
        """
        # 1. Search
        self._search(current_name)

        # 2. Edit click
        self._click_edit_btn()
        time.sleep(2)

        # 3. Name field mein suffix add karo — original jaisa send_keys
        name_field = self.wait.until(EC.visibility_of_element_located(self.NAME_INPUT))
        name_field.send_keys(str(new_name_suffix))
        time.sleep(0.5)

        # 4. Update submit
        update_btn = self.wait.until(EC.element_to_be_clickable(self.UPDATE_BTN))
        self.driver.execute_script("arguments[0].click();", update_btn)
        time.sleep(4)

        edited_name = f"{current_name}{new_name_suffix}"
        print(f"   ✅ Sensor updated: '{current_name}' → '{edited_name}'")
        return edited_name

    def delete_sensor(self, name: str):
        """Name se search karo phir delete karo"""
        # Search
        self._search(name)

        # Delete click
        self._click_delete_btn()
        time.sleep(1)

        # Confirm
        confirm = self.wait.until(EC.element_to_be_clickable(self.DELETE_CONFIRM))
        self.driver.execute_script("arguments[0].click();", confirm)
        time.sleep(5)
        print(f"   ✅ Sensor deleted: '{name}'")

    # ================================================================
    # VERIFICATION METHODS
    # ================================================================

    def verify_sensor_exists(self, name: str) -> bool:
        try:
            self.wait.until(
                EC.presence_of_element_located(self.sensor_name_in_table(name))
            )
            return True
        except Exception:
            return False

    def verify_sensor_deleted(self, name: str) -> bool:
        try:
            self.wait.until(
                EC.invisibility_of_element_located(self.sensor_name_in_table(name))
            )
            return True
        except Exception:
            return False