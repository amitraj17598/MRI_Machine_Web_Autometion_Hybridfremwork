import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.sanity
class TestLogin:
    # 'driver' fixture conftest.py se automatically aa jayega
    def test_login_valid_user(self, driver):
        # 1. Login Page load karna
        driver.get("http://103.192.198.186:8001/")

        # 2. Login Actions
        login = LoginPage(driver)
        login.login("superadmin@nexustechinnov.com", "secret")

        # 3. Dashboard Verification
        dashboard = DashboardPage(driver)

        # Assertions (Success verify karne ke liye)
        assert dashboard.is_dashboard_visible(), "❌ Error: Dashboard load nahi hua!"
        assert dashboard.is_user_icon_visible(), "❌ Error: User profile icon nahi dikh raha!"

    @pytest.mark.regression
    def test_logout(self, driver):
        # Yahan aap dusra test case bhi add kar sakte hain
        pass