# import pytest
# import os
# import sys
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from datetime import datetime
#
# # Project root ko path mein add karna taaki 'utilities' mil sake
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
#
# from pages.login_page import LoginPage
# from utilities.Readconfigurations import ReadConfig
#
#
# @pytest.fixture
# def driver():
#     chrome_options = Options()
#     chrome_options.add_argument("--incognito")  # 🔥 Incognito mode sabse best hai popups ke liye
#     chrome_options.add_argument("--disable-gpu")
#
#     # Baki purani settings rehne dein...
#     prefs = {"credentials_enable_service": False, "profile.password_manager_enabled": False}
#     chrome_options.add_experimental_option("prefs", prefs)
#
#     driver = webdriver.Chrome(options=chrome_options)
#     driver.maximize_window()
#     yield driver
#     driver.quit()
#
# @pytest.fixture
# def login_setup(driver):
#     # Data ReadConfig class se aa raha hai
#     url = ReadConfig.get_url()
#     user = ReadConfig.get_username()
#     pwd = ReadConfig.get_password()
#
#     driver.get(url)
#     login = LoginPage(driver)
#     login.login(user, pwd)
#     return driver
#
#
# # ================= SCREENSHOT HOOK (AUTOMATIC) =================
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#
#     if rep.when == 'call' and rep.failed:
#         try:
#             # login_setup fixture se driver uthana
#             driver = item.funcargs.get('login_setup')
#             if driver:
#                 if not os.path.exists("screenshots"):
#                     os.makedirs("screenshots")
#
#                 timestamp = datetime.now().strftime('%H-%M-%S')
#                 file_name = f"screenshots/{item.name}_{timestamp}.png"
#
#                 driver.save_screenshot(file_name)
#                 print(f"\n📸 Test Failed! Screenshot saved at: {file_name}")
#         except Exception as e:
#             print(f"❌ Screenshot failed: {e}")





# # direct chrome mode
#
# import pytest
# import os
# import sys
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from datetime import datetime
#
# # Project root ko path mein add karna
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
#
# from pages.login_page import LoginPage
# from utilities.Readconfigurations import ReadConfig
#
#
# @pytest.fixture
# def driver():
#     chrome_options = Options()
#
#     # --- Incognito hata diya gaya hai ---
#     chrome_options.add_argument("--disable-gpu")
#     chrome_options.add_argument("--start-maximized")  # Window ko shuru se hi maximize karne ke liye
#
#     # Password manager popups ko rokne ke liye
#     prefs = {
#         "credentials_enable_service": False,
#         "profile.password_manager_enabled": False
#     }
#     chrome_options.add_experimental_option("prefs", prefs)
#     chrome_options.add_experimental_option("excludeSwitches",
#                                            ["enable-automation"])  # 'Chrome is being controlled...' hatane ke liye
#
#     driver = webdriver.Chrome(options=chrome_options)
#     yield driver
#     driver.quit()
#
#
# @pytest.fixture
# def login_setup(driver):
#     url = ReadConfig.get_url()
#     user = ReadConfig.get_username()
#     pwd = ReadConfig.get_password()
#
#     driver.get(url)
#     login = LoginPage(driver)
#     login.login(user, pwd)
#     return driver
#
#
# # ================= SCREENSHOT HOOK (AUTOMATIC) =================
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#
#     if rep.when == 'call' and rep.failed:
#         try:
#             driver = item.funcargs.get('login_setup')
#             if driver:
#                 if not os.path.exists("screenshots"):
#                     os.makedirs("screenshots")
#
#                 timestamp = datetime.now().strftime('%H-%M-%S')
#                 file_name = f"screenshots/{item.name}_{timestamp}.png"
#
#                 driver.save_screenshot(file_name)
#                 print(f"\n📸 Test Failed! Screenshot saved at: {file_name}")
#         except Exception as e:
#             print(f"❌ Screenshot failed: {e}")



################BDD+PYTEST################################################
import pytest
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from datetime import datetime

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pages.login_page import LoginPage
from utilities.Readconfigurations import ReadConfig


@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--start-maximized")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def login_setup(driver, request):
    url  = ReadConfig.get_url()
    user = ReadConfig.get_username()
    pwd  = ReadConfig.get_password()
    driver.get(url)
    login = LoginPage(driver)
    login.login(user, pwd)

    # ── pytest-bdd fix: driver ko node pe store karo ──────────────────────
    request.node._selenium_driver = driver

    return driver


# ── Generic page factory — har page ke liye conftest update nahi karna ────────
@pytest.fixture(scope="function")
def get_page(login_setup):
    """
    Usage step file mein:
        def step(get_page):
            page = get_page(DashboardPage)
            page = get_page(AnalyticsPage)
            page = get_page(CustomerPage)
    """
    def _factory(page_class):
        return page_class(login_setup)
    return _factory


# ── Shortcut fixtures — sirf agar directly chahiye ───────────────────────────
@pytest.fixture(scope="function")
def page(login_setup):
    from pages.dashboard_page import DashboardPage
    return DashboardPage(login_setup)


# ================= SCREENSHOT HOOK ===========================================
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == 'call' and rep.failed:
        driver = None
        try:
            # ── Method 1: pytest-bdd — node pe store kiya hua driver ────────
            driver = getattr(item, '_selenium_driver', None)

            # ── Method 2: Normal pytest — funcargs se seedha ─────────────────
            if driver is None:
                driver = item.funcargs.get('login_setup') or \
                         item.funcargs.get('driver')

            # ── Method 3: Last resort — koi bhi selenium driver dhundho ─────
            if driver is None:
                for val in item.funcargs.values():
                    if hasattr(val, 'save_screenshot'):
                        driver = val
                        break

            # ── Screenshot lo ─────────────────────────────────────────────────
            if driver:
                os.makedirs("screenshots", exist_ok=True)
                timestamp = datetime.now().strftime('%H-%M-%S')
                file_name = f"screenshots/{item.name}_{timestamp}.png"
                driver.save_screenshot(file_name)
                print(f"\n📸 Screenshot saved: {file_name}")
            else:
                print("\n⚠️  Screenshot skip: driver nahi mila")

        except Exception as e:
            print(f"\n❌ Screenshot failed: {e}")