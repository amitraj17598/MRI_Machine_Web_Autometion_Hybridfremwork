#  # manually
# from selenium import webdriver
# from selenium.webdriver import Keys
# from selenium.webdriver.common.by import By
# import time
#
# from selenium.webdriver.common.devtools.v145.input_ import DragData
#
#
# def  test_add_sites():
#     driver = webdriver.Chrome()
#     driver.implicitly_wait(10)
#     driver.maximize_window()
#     driver.get("http://103.192.198.186:8001/")
#     driver.find_element(By.XPATH, "//input[@placeholder='Enter your email']").send_keys("superadmin@nexustechinnov.com")
#     driver.find_element(By.XPATH, "//input[@placeholder='Enter password']").send_keys("secret")
#     driver.find_element(By.XPATH, "//button[normalize-space()='Sign In']").click()
#
#     time.sleep(7)



############################################################
import pytest
import random
from pages.roles_permissions_page import RolesPermissionsPage

ROLE_DATA = {
    "name"        : f"amit_{random.randint(100, 999)}",
    "permissions" : ["NOTIFICATION_DELETE", "NOTIFICATION_UPDATE"],
}

_shared = {
    "role_name"   : ROLE_DATA["name"],
    "edited_name" : ROLE_DATA["name"] + "_edited",
}


class TestRolesPermissions:

    @pytest.fixture(autouse=True)
    def setup(self, login_setup):
        self.roles       = RolesPermissionsPage(login_setup)
        self.role_name   = _shared["role_name"]
        self.edited_name = _shared["edited_name"]

    @pytest.mark.run(order=1)
    def test_create_role(self):
        self.roles.navigate_to_roles()
        self.roles.create_role(self.role_name, ROLE_DATA["permissions"])
        print(f"✅ CREATE PASSED: {self.role_name}")

    @pytest.mark.run(order=2)
    def test_search_role(self):
        self.roles.navigate_to_roles()
        self.roles.search_role(self.role_name)
        print(f"✅ SEARCH PASSED: {self.role_name}")

    @pytest.mark.run(order=3)
    def test_edit_role(self):
        self.roles.navigate_to_roles()
        self.roles.edit_role(self.role_name, self.edited_name)
        print(f"✅ EDIT PASSED: {self.role_name} → {self.edited_name}")

    @pytest.mark.run(order=4)
    def test_delete_role(self):
        self.roles.navigate_to_roles()
        self.roles.delete_role(self.edited_name)
        assert self.roles.verify_role_deleted(self.edited_name), f"❌ '{self.edited_name}' delete nahi hua!"
        print(f"✅ DELETE PASSED: {self.edited_name} deleted!")