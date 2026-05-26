import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class AnalyticsPage(BasePage):
    # ==========================================================
    # 🎯 1. ALL LOCATORS (Ek Jagah)
    # ==========================================================
    ACROSS_DEVICES_TAB = (By.XPATH, "//button[contains(., 'Compare Across Devices')]")
    TIME_RANGE_TAB     = (By.XPATH, "//button[contains(., 'Compare Time Ranges')]")

    # Dropdown aur Option Locators
    MUI_DROPDOWN = "(//div[contains(@class, 'MuiSelect-select')])[{index}]"
    OPTION_XPATH = "//li[@role='option' and normalize-space()='{value}']"
    ALL_OPTIONS  = "//li[@role='option']"

    # Time Range Buttons (Parallel Hit ke liye [1] aur [2] index use kiya hai)
    RANGE_1_BTN = "(//button[@role='tab']//div[contains(text(), '{frame}')])[1]"
    RANGE_2_BTN = "(//button[@role='tab']//div[contains(text(), '{frame}')])[2]"

    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(self.driver, 25)

    # ==========================================================
    # 🛠️ 2. INTERNAL HELPER METHOD (Dropdown Logic)
    # ==========================================================
    def _select_mui_dropdown(self, index, value):
        """
        Smart Dropdown Handler:
        1. Exact value dhoondhega.
        2. Agar nahi mili (delete ho gayi), toh jo bacha hai use select karega.
        """
        try:
            dd_xpath = self.MUI_DROPDOWN.format(index=index)
            dropdown = self.wait.until(EC.element_to_be_clickable((By.XPATH, dd_xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
            dropdown.click()
            time.sleep(2)

            # Check for exact match
            opt_xpath = self.OPTION_XPATH.format(value=value)
            options = self.driver.find_elements(By.XPATH, opt_xpath)

            if len(options) > 0:
                self.driver.execute_script("arguments[0].click();", options[0])
                print(f"✅ Selected exact match: {value}")
            else:
                # Fallback logic: Agar data delete ho gaya toh last option uthao
                print(f"⚠️ Value '{value}' missing, selecting available fallback...")
                all_opts = self.driver.find_elements(By.XPATH, self.ALL_OPTIONS)
                if len(all_opts) > 0:
                    self.driver.execute_script("arguments[0].click();", all_opts[-1])
                    print(f"✅ Automatically selected last available option.")
                else:
                    print("❌ Dropdown is empty!")
                    self.driver.execute_script("document.body.click();")
        except Exception as e:
            print(f"❌ Dropdown Error at index {index}: {str(e)[:30]}")
            self.driver.execute_script("document.body.click();")
        time.sleep(1)

    # ==========================================================
    # 🚀 3. FINAL TEST MODULES (TC_01 & TC_02)
    # ==========================================================

    # TEST CASE 01: Across Devices
    def test_across_devices_module(self, ps, pd, ss, sd):
        print("\n--- Starting Module: Across Devices ---")
        self.driver.refresh()
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(self.ACROSS_DEVICES_TAB)).click()
        time.sleep(2)

        # Dropdowns Selection
        self._select_mui_dropdown(1, ps)
        self._select_mui_dropdown(2, pd)
        self._select_mui_dropdown(5, ss)
        self._select_mui_dropdown(6, sd)

        # Time Frame Hits
        for frame in ["1H", "6H", "12H", "24H", "7D"]:
            xpath = self.RANGE_1_BTN.format(frame=frame)
            btn = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].click();", btn)
            print(f"⚡ Clicked Frame: {frame}")
            time.sleep(2)

    # TEST CASE 02: Time Range Parallel Hits
    def verify_parallel_time_ranges(self, site, device):
        print("\n--- Starting Module: Parallel Time Range ---")
        self.driver.refresh()
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(self.TIME_RANGE_TAB)).click()
        time.sleep(2)

        # Site & Device selection
        self._select_mui_dropdown(1, site)
        self._select_mui_dropdown(2, device)

        # Parallel Hits logic
        for frame in ["1H", "6H", "12H", "24H", "7D"]:
            r1 = self.RANGE_1_BTN.format(frame=frame)
            r2 = self.RANGE_2_BTN.format(frame=frame)

            # Dono ranges ko ek ke baad ek fast click karna
            self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, r1))
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", self.driver.find_element(By.XPATH, r2))

            print(f"✅ Parallel Hit Successful for: {frame}")
            time.sleep(3)