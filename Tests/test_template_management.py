import pytest
from pages.template_management_page import TemplateManagementPage


# ============================================================
# TEST DATA  —  sirf yahan change karo
# ============================================================
TEMPLATE_NAME         = "Automation Template"
TEMPLATE_NAME_UPDATED = "Automation Template Updated"
DESCRIPTION           = "Automation test for template management"
SENSOR                = None   # None = auto-select pehla option


# ============================================================
# FIXTURE
# ============================================================
@pytest.fixture(scope="function")
def template_page(login_setup):
    """
    Login ke baad Template section pe navigate karo.
    login_setup → already logged-in driver return karta hai.
    """
    page = TemplateManagementPage(login_setup)
    page.navigate_to()
    return page


# ============================================================
# TESTS
# ============================================================

class TestTemplateManagement:

    def test_01_create_template(self, template_page):
        """Naya template create hona chahiye"""
        template_page.create_template(
            name=TEMPLATE_NAME,
            description=DESCRIPTION,
            sensor=SENSOR,
        )
        template_page.search_by_name(TEMPLATE_NAME)
        assert template_page.is_template_visible(TEMPLATE_NAME), (
            f"❌ Template '{TEMPLATE_NAME}' create hone ke baad table mein nahi mila"
        )

    def test_02_edit_template(self, template_page):
        """Template ka naam update hona chahiye"""
        template_page.search_by_name(TEMPLATE_NAME)
        template_page.edit_template(new_name=TEMPLATE_NAME_UPDATED)
        template_page.search_by_name(TEMPLATE_NAME_UPDATED)
        assert template_page.is_template_visible(TEMPLATE_NAME_UPDATED), (
            f"❌ Updated naam '{TEMPLATE_NAME_UPDATED}' table mein nahi mila"
        )

    def test_03_delete_template(self, template_page):
        """Template delete hone ke baad table mein nahi dikhna chahiye"""
        template_page.search_by_name(TEMPLATE_NAME_UPDATED)
        template_page.delete_template()
        template_page.search_by_name(TEMPLATE_NAME_UPDATED)
        assert template_page.is_template_gone(TEMPLATE_NAME_UPDATED), (
            f"❌ Template '{TEMPLATE_NAME_UPDATED}' delete hone ke baad bhi dikh raha hai"
        )
 # manually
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
#     driver.find_element(By.XPATH, "//span[normalize-space()='Template']").click()
#     driver.find_element(By.XPATH, "//button[normalize-space()='Add Template']").click()
#     driver.find_element(By.XPATH, "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/input[1]").send_keys("amit")
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/input[1]").send_keys("Automation test for template management")
#     driver.find_element(By.XPATH, "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]").click()
#     driver.find_element(By.XPATH, "/html[1]/body[1]/div[2]/div[3]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]").click()
#     time.sleep(7)
#     driver.find_element(By.XPATH, "//button[normalize-space()='Create Template']").click()