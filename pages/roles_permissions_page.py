from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class RolesPermissionsPage(BasePage):

    # LOCATORS
    NAV_MENU        = (By.XPATH, "//span[normalize-space()='Roles & Permissions']")
    ADD_ROLE_BTN    = (By.XPATH, "//button[normalize-space()='Add Role']")
    CREATE_BTN      = (By.XPATH, "//button[normalize-space()='Create']")
    UPDATE_BTN      = (By.XPATH, "//button[normalize-space()='Save']")
    DELETE_CONFIRM  = (By.XPATH, "//button[normalize-space()='Yes']")
    ROLE_NAME_INPUT = (By.XPATH, "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/input[1]")
    PERMISSIONS_DD  = (By.XPATH, "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]")
    SEARCH_INPUT    = (By.XPATH, "//input[@placeholder='Search roles...']")

    # Table Actions — search ke baad tr[1] use karo
    EDIT_BTN   = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/table[1]/tbody[1]/tr[1]/td[3]/div[1]/*[name()='svg'][1]")
    DELETE_BTN = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/table[1]/tbody[1]/tr[1]/td[3]/div[1]/*[name()='svg'][2]")

    # Success message — create/update ke baad toast/snackbar
    SUCCESS_MSG = (By.XPATH, "//*[contains(@class,'success') or contains(@class,'toast') or contains(@class,'snackbar') or contains(@class,'alert')]")

    def navigate_to_roles(self):
        self.click(self.NAV_MENU)

    def create_role(self, role_name: str, permissions: list):
        self.click(self.ADD_ROLE_BTN)
        self.send_keys(self.ROLE_NAME_INPUT, role_name)
        self.click(self.PERMISSIONS_DD)
        for perm in permissions:
            self.click((By.XPATH, f"//li[normalize-space()='{perm}']"))
        # Dropdown close — input parent pe JS click
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(By.XPATH,
                "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/input[1]/.."
            )
        )
        # CREATE — JS click to avoid li intercept
        self.driver.execute_script(
            "arguments[0].click();",
            self.driver.find_element(*self.CREATE_BTN)
        )

    def verify_success_message(self) -> bool:
        """Create/Update ke baad success toast verify karo"""
        try:
            self.wait.until(EC.presence_of_element_located(self.SUCCESS_MSG))
            print("   ✅ Success message mila!")
            return True
        except Exception:
            print("   ⚠️ Success message nahi mila")
            return False

    def search_role(self, name: str):
        self.send_keys(self.SEARCH_INPUT, name)

    def edit_role(self, current_name: str, new_name: str):
        self.search_role(current_name)
        # SVG pe seedha .click()
        self.driver.find_element(*self.EDIT_BTN).click()
        field = self.find_element(self.ROLE_NAME_INPUT)
        field.send_keys(Keys.CONTROL + "a")
        field.send_keys(new_name)
        self.click(self.UPDATE_BTN)

    def delete_role(self, name: str):
        self.search_role(name)
        # SVG pe seedha .click()
        self.driver.find_element(*self.DELETE_BTN).click()
        self.click(self.DELETE_CONFIRM)

    def verify_role_exists(self, name: str) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located(
                (By.XPATH, f"//*[normalize-space(text())='{name}']")
            ))
            return True
        except Exception:
            return False

    def verify_role_deleted(self, name: str) -> bool:
        try:
            self.wait.until(EC.invisibility_of_element_located(
                (By.XPATH, f"//*[normalize-space(text())='{name}']")
            ))
            return True
        except Exception:
            return False