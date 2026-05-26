import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class NotificationPage(BasePage):
    # ==========================================================
    # 🎯 1. CENTRALIZED LOCATORS (Sab ek jagah)
    # ==========================================================
    # Sidebar Menu
    NOTIFICATION_MENU_LINK = (By.XPATH, "//span[contains(text(), 'Alert Notification')]")

    # Page Header & Buttons
    PAGE_TITLE = (By.XPATH, "//h6[contains(text(), 'Alert Notifications')]")
    MARK_ALL_READ_BTN = (By.XPATH, "//button[contains(., 'MARK ALL AS READ')]")

    # MUI Dropdowns (Site=1, Device=2, Severity=3 as per screenshot)
    MUI_DROPDOWN_XPATH = "(//div[contains(@class, 'MuiSelect-select')])[{index}]"
    OPTION_XPATH = "//li[@role='option' and normalize-space()='{value}']"
    ALL_OPTIONS_XPATH = "//li[@role='option']"

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(self.driver, 25)

    # ==========================================================
    # 🛠️ 2. REUSABLE HELPER METHODS
    # ==========================================================

    def navigate_to_notification_page(self):
        """Sidebar se Alert Notification page par le jayega."""
        try:
            menu = self.wait.until(EC.element_to_be_clickable(self.NOTIFICATION_MENU_LINK))
            menu.click()
            time.sleep(2)
            print("✅ Navigated to Alert Notification Page")
        except Exception as e:
            print(f"❌ Could not navigate to Notification page: {str(e)[:30]}")

    def _select_filter_dropdown(self, index, value):
        """Smart Dropdown Logic: Exact match dhoondhega, nahi toh last available select karega."""
        try:
            # Dropdown open karo
            xpath = self.MUI_DROPDOWN_XPATH.format(index=index)
            dropdown = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
            dropdown.click()
            time.sleep(2)

            # Exact match check karo
            opt_path = self.OPTION_XPATH.format(value=value)
            options = self.driver.find_elements(By.XPATH, opt_path)

            if len(options) > 0:
                self.driver.execute_script("arguments[0].click();", options[0])
                print(f"✅ Filter Selected: {value}")
            else:
                # Fallback: Agar item delete ho gaya hai toh last wala select karo
                print(f"⚠️ Value '{value}' missing, selecting fallback option...")
                all_opts = self.driver.find_elements(By.XPATH, self.ALL_OPTIONS_XPATH)
                if len(all_opts) > 0:
                    self.driver.execute_script("arguments[0].click();", all_opts[-1])
                    print(f"✅ Automatically selected last available option.")
                else:
                    print("❌ Dropdown list is empty!")
                    self.driver.execute_script("document.body.click();")
        except Exception as e:
            print(f"❌ Dropdown Error at index {index}: {str(e)[:30]}")
            self.driver.execute_script("document.body.click();")
        time.sleep(1.5)

    # ==========================================================
    # 🚀 3. TEST ACTIONS
    # ==========================================================

    def apply_notification_filters(self, site_val, device_val, severity_val):
        """Teeno filters (Site, Device, Severity) ek saath apply karne ke liye."""
        print("\n--- Applying Notification Filters ---")

        # 1. Site Dropdown (Index 1)
        self._select_filter_dropdown(1, site_val)

        # 2. Device Dropdown (Index 2)
        self._select_filter_dropdown(2, device_val)

        # 3. Severity Dropdown (Index 3)
        self._select_filter_dropdown(3, severity_val)

    def click_mark_all_as_read(self):
        """Mark All As Read button click logic."""
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.MARK_ALL_READ_BTN))
            btn.click()
            print("✅ Clicked: MARK ALL AS READ")
            time.sleep(2)
        except Exception as e:
            print("❌ Mark All Read button not found or already read.")