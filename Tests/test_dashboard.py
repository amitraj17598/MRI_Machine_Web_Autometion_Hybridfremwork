# from pages.login_page import LoginPage
# from pages.dashboard_page import DashboardPage
#
#
# def test_dashboard(driver):
#     driver.get("http://103.192.198.186:8001/")
#
#     login = LoginPage(driver)
#     login.login("superadmin@nexustechinnov.com", "secret")
#
#     dashboard = DashboardPage(driver)
#     dashboard.wait_for_dashboard()
#
#     assert dashboard.is_dashboard_visible()
#     assert dashboard.is_user_icon_visible()
# import time
#
# ######new##############
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
#
# def test_dashbord_workflo():
#
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     driver.implicitly_wait(10)
#
#     driver.get("http://103.192.198.186:8001/")
#
#     driver.find_element(By.XPATH, "//input[@placeholder='Enter your email']").send_keys("superadmin@nexustechinnov.com")
#     driver.find_element(By.XPATH, "//input[@placeholder='Enter password']").send_keys("secret")
#     driver.find_element(By.XPATH, "//button[normalize-space()='Sign In']").click()
#
#     time.sleep(7)
#     driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]").click()
#     driver.find_element(By.XPATH,"//li[normalize-space()='ramesh']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Asset Details']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]").click()
#     driver.find_element(By.XPATH,"//a[@aria-label='Close popup']").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Apply Filters']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Asset Details']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]").click()
#     driver.find_element(By.XPATH,"//a[@aria-label='Close popup']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Asset Details']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]").click()
#     driver.find_element(By.XPATH,"//a[@aria-label='Close popup']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[3]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Apply Filters']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[4]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Apply Filters']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Asset Details']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]").click()
#     driver.find_element(By.XPATH,"//a[@aria-label='Close popup']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]").click()
#     driver.find_element(By.XPATH,"//li[normalize-space()='Phantom Health Care']").click()
#     driver.find_element(By.XPATH,"//div[@class='leaflet-marker-icon leaflet-zoom-animated leaflet-interactive']//*[name()='svg']").click()
#     driver.find_element(By.XPATH,"//div[@class='leaflet-marker-icon leaflet-zoom-animated leaflet-interactive']//*[name()='svg']").click()
#     driver.find_element(By.XPATH,"//button[normalize-space()='Asset Details']").click()
#     driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]")
#     driver.find_element(By.XPATH,"//a[@aria-label='Close popup']").click()
#     time.sleep(7)
#
#
#
# def test_side_button():
#         driver = webdriver.Chrome()
#         driver.maximize_window()
#         driver.implicitly_wait(10)
#
#         driver.get("http://103.192.198.186:8001/")
#
#         driver.find_element(By.XPATH, "//input[@placeholder='Enter your email']").send_keys(
#             "superadmin@nexustechinnov.com")
#         driver.find_element(By.XPATH, "//input[@placeholder='Enter password']").send_keys("secret")
#         driver.find_element(By.XPATH, "//button[normalize-space()='Sign In']").click()
#
#         time.sleep(7)
#         driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]/div[1]/div[3]/button[1]").click()
#         driver.find_element(By.XPATH, "//tbody/tr[3]/td[1]").click()
#         driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[2]").click()
#         time.sleep(5)
#         driver.find_element(By.XPATH,
#                             "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]").click()
#         time.sleep(3)
#         driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]").click()
#         time.sleep(5)
#         driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]").click()
#         time.sleep(3)
#         driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[4]").click()
#         time.sleep(5)
#         driver.find_element(By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]").click()
#
#         quit()

#
# import time
# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# BASE_URL = "http://103.192.198.186:8001/"
# EMAIL    = "superadmin@nexustechinnov.com"
# PASSWORD = "secret"
# WAIT     = 15
#
# # ── Parameter lists ────────────────────────────────────────────────────────────
#
# # Environment Sensor — sirf 2 parameters
# ENV_PARAMETERS = ["Humidity", "Temperature"]
#
# # Energy Analytics — 10 parameters
# # Screenshot mein "Show Less ↑" dikh raha hai yaani pehle 5 visible hote hain
# # phir "Show More" / scroll se baaki 5 aate hain
# ENERGY_PARAMETERS_FIRST_5 = [
#     "Frequency",
#     "Power Factor",
#     "Voltage B-N",
#     "Voltage Y-N",
#     "Voltage R-N",
# ]
# ENERGY_PARAMETERS_REMAINING_5 = [
#     "B Phase Current",
#     "Y Phase Current",
#     "R Phase Current",
#     "Active Power Total",
#     "Active Energy Total",
# ]
#
# # MRI — first 5 seedhe visible, baaki 9 "View All Parameters" ke baad
# MRI_PARAMETERS_FIRST_5 = [
#     "Compressor Status 1",
#     "Helium Digital Control",
#     "Shield Temperature (Si410)",
#     "Recondense Temp (RuO)",
#     "Recondense Temp (Si410)",
# ]
# MRI_PARAMETERS_REMAINING_9 = [
#     "Water Temperature",
#     "Water Flow",
#     "Error Code 4",
#     "Error Code 3",
#     "Error Code 2",
#     "Error Code 1",
#     "Coldhead Temp (RuO)",
#     "Helium Pressure",
#     "Helium Level",
# ]
#
# # Chart time buttons (Detailed View)
# CHART_TIME_BUTTONS = ["1H", "6H", "12H", "24H", "7D"]
#
# # Tabular View time buttons
# TABULAR_TIME_BUTTONS = ["1 Hour", "6 Hour", "12 Hour", "24 Hour", "7 Days"]
#
#
# # ── Driver fixture ─────────────────────────────────────────────────────────────
# @pytest.fixture
# def driver():
#     d = webdriver.Chrome()
#     d.maximize_window()
#     yield d
#     d.quit()
#
#
# # ── Helpers ────────────────────────────────────────────────────────────────────
# def wclick(driver, xpath, timeout=WAIT):
#     WebDriverWait(driver, timeout).until(
#         EC.element_to_be_clickable((By.XPATH, xpath))
#     ).click()
#
#
# def js_click(driver, xpath, timeout=WAIT):
#     el = WebDriverWait(driver, timeout).until(
#         EC.presence_of_element_located((By.XPATH, xpath))
#     )
#     driver.execute_script("arguments[0].scrollIntoView(true);", el)
#     # SVG/path elements directly clickable nahi hote — nearest clickable ancestor use karo
#     driver.execute_script("""
#         var el = arguments[0];
#         var tag = el.tagName ? el.tagName.toLowerCase() : '';
#         if (tag === 'svg' || tag === 'path' || tag === 'g' || tag === 'use' || tag === 'circle') {
#             var parent = el.parentElement;
#             while (parent) {
#                 var pTag = parent.tagName.toLowerCase();
#                 if (pTag === 'button' || pTag === 'a') {
#                     parent.click();
#                     return;
#                 }
#                 parent = parent.parentElement;
#             }
#         }
#         el.click();
#     """, el)
#
#
# def login(driver):
#     driver.get(BASE_URL)
#     WebDriverWait(driver, WAIT).until(
#         EC.presence_of_element_located(
#             (By.XPATH, "//input[@placeholder='Enter your email']")
#         )
#     ).send_keys(EMAIL)
#     driver.find_element(By.XPATH, "//input[@placeholder='Enter password']").send_keys(PASSWORD)
#     driver.find_element(By.XPATH, "//button[normalize-space()='Sign In']").click()
#     WebDriverWait(driver, 25).until(
#         EC.presence_of_element_located(
#             (By.XPATH, "//button[normalize-space()='Map View']")
#         )
#     )
#     print("[OK] Login ho gaya")
#
#
# def asset_details_open_and_close(driver):
#     wclick(driver, "//button[normalize-space()='Asset Details']")
#     time.sleep(2)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]"
#         "/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]"
#         "/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]"
#     )
#     time.sleep(1)
#     js_click(driver, "//a[@aria-label='Close popup']")
#     time.sleep(1)
#     print("[OK] Asset Details open/close ho gaya")
#
#
# def open_side_panel_and_row(driver):
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[1]/div[1]/div[3]/button[1]"
#     )
#     time.sleep(2)
#     print("[OK] Side panel khul gaya")
#     wclick(driver, "//tbody/tr[3]/td[1]")
#     time.sleep(2)
#     print("[OK] Row 3 click ho gayi")
#
#
# def open_template_tab(driver, tab_name):
#     """Template tab click karo aur Detailed View open karo."""
#     wclick(driver, f"//button[normalize-space()='{tab_name}']")
#     time.sleep(3)
#     print(f"[OK] {tab_name} tab open")
#     for btn_xpath in [
#         "//button[normalize-space()='Detailed View']",
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[2]",
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[1]",
#     ]:
#         try:
#             js_click(driver, btn_xpath, timeout=5)
#             time.sleep(3)
#             print("[OK] Detail view open ho gaya")
#             return
#         except Exception:
#             continue
#     print("[WARN] Detail button nahi mila")
#
#
# def click_time_button(driver, label):
#     """Chart ke time button click karo: 1H, 6H, 12H, 24H, 7D."""
#     xpaths = [
#         f"//button[normalize-space()='{label}']",
#         f"//button[contains(normalize-space(),'{label}')]",
#     ]
#     for xp in xpaths:
#         try:
#             el = WebDriverWait(driver, WAIT).until(
#                 EC.element_to_be_clickable((By.XPATH, xp))
#             )
#             el.click()
#             time.sleep(2)
#             print(f"[OK] Chart time button: {label}")
#             return
#         except Exception:
#             continue
#     print(f"[WARN] Time button nahi mila: {label}")
#
#
# def click_parameter(driver, name):
#     """
#     Left panel mein parameter click karo.
#     Pehle exact match, phir contains() se partial match bhi try karo.
#     """
#     # Exact match XPaths
#     exact_xpaths = [
#         f"//p[normalize-space()='{name}']",
#         f"//span[normalize-space()='{name}']",
#         f"//div[normalize-space()='{name}']",
#         f"//*[normalize-space(text())='{name}']",
#     ]
#     # Contains match (partial) — spaces/encoding issues ke liye
#     partial_xpaths = [
#         f"//p[contains(normalize-space(),'{name}')]",
#         f"//span[contains(normalize-space(),'{name}')]",
#         f"//div[contains(@class,'cursor') and contains(normalize-space(),'{name}')]",
#         f"//*[contains(normalize-space(text()),'{name}')]",
#     ]
#
#     for xp in exact_xpaths + partial_xpaths:
#         try:
#             el = WebDriverWait(driver, 4).until(
#                 EC.presence_of_element_located((By.XPATH, xp))
#             )
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
#             time.sleep(0.4)
#             # Pehle normal click, phir JS click
#             try:
#                 el.click()
#             except Exception:
#                 driver.execute_script("arguments[0].click();", el)
#             time.sleep(2)
#             print(f"[OK] {name} click ho gaya")
#             return
#         except Exception:
#             continue
#     print(f"[WARN] {name} nahi mila")
#
#
# def click_download_icon(driver):
#     """
#     Orange circle download button — exact XPath browser inspect se liya.
#     Ye ek div element hai isliye js_click use karo.
#     """
#     xpaths = [
#         # Exact absolute XPath — browser se copy kiya
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]",
#         # Relative fallbacks
#         "//button[.//*[contains(@class,'lucide-download')]]",
#         "//button[@aria-label='Download' or @aria-label='download' or @title='Download']",
#     ]
#     for xp in xpaths:
#         try:
#             el = WebDriverWait(driver, 5).until(
#                 EC.presence_of_element_located((By.XPATH, xp))
#             )
#             driver.execute_script("arguments[0].scrollIntoView(true);", el)
#             driver.execute_script("arguments[0].click();", el)
#             time.sleep(2)
#             print("[OK] Download icon click ho gaya")
#             return
#         except Exception:
#             continue
#     print("[WARN] Download icon nahi mila — skip kar rahe hain")
#
#
# def run_parameter_flow(driver, param_name, with_download=True):
#     """Click parameter → 1H→6H→12H→24H→7D → Download."""
#     click_parameter(driver, param_name)
#     for btn in CHART_TIME_BUTTONS:
#         click_time_button(driver, btn)
#     if with_download:
#         click_download_icon(driver)
#     print(f"[OK] {param_name} complete")
#
#
# def click_view_all_parameters(driver):
#     """
#     'View All Parameters →' button click karo.
#     Scroll karo parameter panel mein neeche tak, phir button dhundo.
#     """
#     xpaths = [
#         "//button[normalize-space()='View All Parameters →']",
#         "//button[contains(normalize-space(),'View All Parameters')]",
#         "//a[contains(normalize-space(),'View All Parameters')]",
#         "//*[contains(normalize-space(),'View All Parameters')]",
#     ]
#     for xp in xpaths:
#         try:
#             el = WebDriverWait(driver, 8).until(
#                 EC.presence_of_element_located((By.XPATH, xp))
#             )
#             driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
#             time.sleep(0.5)
#             driver.execute_script("arguments[0].click();", el)
#             time.sleep(3)
#             print("[OK] View All Parameters click ho gaya")
#             return
#         except Exception:
#             continue
#     print("[WARN] View All Parameters nahi mila")
#
#
# def scroll_parameter_panel_down(driver):
#     """
#     Parameter overview panel ko scroll down karo taaki
#     'View All Parameters' button ya remaining parameters visible ho jayein.
#     """
#     try:
#         # Parameter list container ko scroll karo
#         panel_xpaths = [
#             "//div[contains(@class,'overflow') and .//p[contains(text(),'Compressor')]]",
#             "(//div[@class and .//button[contains(.,'View All')]])[1]",
#             # Fallback: left side panel
#             "(//div[contains(@style,'overflow')])[1]",
#         ]
#         for xp in panel_xpaths:
#             try:
#                 panel = driver.find_element(By.XPATH, xp)
#                 driver.execute_script(
#                     "arguments[0].scrollTop = arguments[0].scrollHeight;", panel
#                 )
#                 time.sleep(1)
#                 print("[OK] Parameter panel scroll ho gaya")
#                 return
#             except Exception:
#                 continue
#         # Last resort: page scroll
#         driver.execute_script("window.scrollBy(0, 400);")
#         time.sleep(1)
#         print("[OK] Page scroll ho gaya")
#     except Exception as e:
#         print(f"[WARN] Scroll fail: {e}")
#
#
# def fill_custom_date_range(driver, days=20):
#     """
#     Custom Date picker — datetime-local input (MuiInputBase).
#     HTML: <input type="datetime-local" id="_r_m_" class="MuiInputBase-input...">
#
#     Problem: send_keys date set nahi karta — time toh set hota hai but date nahi.
#     Solution: JavaScript se nativeInputValueSetter use karo jo React ka
#               synthetic onChange event trigger karta hai.
#
#     Format: YYYY-MM-DDTHH:MM  (e.g. "2026-04-15T00:00")
#     """
#     from datetime import datetime, timedelta
#     from selenium.webdriver.common.keys import Keys
#
#     today     = datetime.now()
#     start_day = today - timedelta(days=days)
#
#     start_str = start_day.strftime("%Y-%m-%dT00:00")
#     end_str   = today.strftime("%Y-%m-%dT23:59")
#
#     print(f"[INFO] Custom Date: {start_str} → {end_str}")
#
#     # React input mein value set karne ka sahi tarika:
#     # nativeInputValueSetter se value set karo + input/change event dispatch karo
#     js_set_value = """
#         var input = arguments[0];
#         var value = arguments[1];
#         var nativeInputValueSetter = Object.getOwnPropertyDescriptor(
#             window.HTMLInputElement.prototype, 'value'
#         ).set;
#         nativeInputValueSetter.call(input, value);
#         input.dispatchEvent(new Event('input', { bubbles: true }));
#         input.dispatchEvent(new Event('change', { bubbles: true }));
#     """
#
#     def set_datetime_input(xpath_list, value, label):
#         for xp in xpath_list:
#             try:
#                 el = WebDriverWait(driver, 5).until(
#                     EC.presence_of_element_located((By.XPATH, xp))
#                 )
#                 driver.execute_script("arguments[0].scrollIntoView(true);", el)
#                 driver.execute_script("arguments[0].removeAttribute('readonly');", el)
#                 # JS se value set karo (React ke liye)
#                 driver.execute_script(js_set_value, el, value)
#                 time.sleep(0.5)
#                 # Fallback: send_keys bhi try karo
#                 try:
#                     el.click()
#                     el.send_keys(Keys.CONTROL + "a")
#                     el.send_keys(value)
#                 except Exception:
#                     pass
#                 time.sleep(0.5)
#                 print(f"[OK] {label} set: {value}")
#                 return True
#             except Exception:
#                 continue
#         print(f"[WARN] {label} input nahi mila")
#         return False
#
#     # ── Start input ─────────────────────────────────────────────────────────
#     set_datetime_input([
#         "//input[@id='_r_m_']",
#         "(//input[@type='datetime-local'])[1]",
#         "(//input[contains(@class,'MuiInputBase-input') and @type='datetime-local'])[1]",
#     ], start_str, "Start")
#     time.sleep(0.5)
#
#     # ── End input ───────────────────────────────────────────────────────────
#     set_datetime_input([
#         "(//input[@type='datetime-local'])[2]",
#         "(//input[contains(@class,'MuiInputBase-input') and @type='datetime-local'])[2]",
#     ], end_str, "End")
#     time.sleep(0.5)
#
#     # Tab/Enter se confirm karo
#     try:
#         el = driver.find_element(By.XPATH, "(//input[@type='datetime-local'])[2]")
#         el.send_keys(Keys.TAB)
#         time.sleep(1)
#     except Exception:
#         pass
#
#     print(f"[OK] Custom date range complete: {start_str} → {end_str}")
#
#
# def run_tabular_view(driver):
#     """
#     Tabular View test:
#     1. 'Tabular View' button click
#     2. Time buttons: 1 Hour → 6 Hour → 12 Hour → 24 Hour → 7 Days
#     3. Custom Date: Start = aaj se 20 din pehle, End = aaj → fill & apply
#     4. Download Excel click
#     """
#     # ── Switch to Tabular View ──────────────────────────────────────────────
#     wclick(driver, "//button[normalize-space()='Tabular View']")
#     time.sleep(3)
#     print("[OK] Tabular View khul gaya")
#
#     # ── Time filter buttons ─────────────────────────────────────────────────
#     for btn in TABULAR_TIME_BUTTONS:
#         try:
#             wclick(driver, f"//button[normalize-space()='{btn}']")
#             time.sleep(2)
#             print(f"[OK] Tabular: {btn}")
#         except Exception:
#             print(f"[WARN] Tabular button nahi mila: {btn}")
#
#     # ── Custom Date — 20 din ka range ───────────────────────────────────────
#     try:
#         wclick(driver, "//button[normalize-space()='Custom Date']", timeout=5)
#         time.sleep(2)
#         print("[OK] Custom Date button click ho gaya")
#         fill_custom_date_range(driver, days=10)
#         time.sleep(2)
#     except Exception as e:
#         print(f"[WARN] Custom Date flow fail: {e}")
#
#     # ── Download Excel ──────────────────────────────────────────────────────
#     for xp in [
#         "//button[normalize-space()='Download Excel']",
#         "//button[contains(normalize-space(),'Download Excel')]",
#         "//button[contains(normalize-space(),'Excel')]",
#     ]:
#         try:
#             wclick(driver, xp, timeout=8)
#             time.sleep(2)
#             print("[OK] Download Excel click ho gaya")
#             return
#         except Exception:
#             continue
#     print("[WARN] Download Excel nahi mila")
#
#
# # ── Test 1: Dashboard Workflow ─────────────────────────────────────────────────
# def test_dashbord_workflo(driver):
#     login(driver)
#     time.sleep(2)
#
#     wclick(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[1]/div[1]/div[1]/div[1]/div[1]"
#     )
#     wclick(driver, "//li[normalize-space()='ramesh']")
#     time.sleep(2)
#     print("[OK] ramesh select ho gaya")
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]"
#     )
#     time.sleep(2)
#     asset_details_open_and_close(driver)
#
#     wclick(driver, "//button[normalize-space()='Apply Filters']")
#     time.sleep(2)
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]"
#     )
#     time.sleep(2)
#     asset_details_open_and_close(driver)
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]"
#     )
#     time.sleep(1)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]"
#     )
#     time.sleep(2)
#     asset_details_open_and_close(driver)
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[1]/div[3]"
#     )
#     wclick(driver, "//button[normalize-space()='Apply Filters']")
#     time.sleep(2)
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[1]/div[4]"
#     )
#     wclick(driver, "//button[normalize-space()='Apply Filters']")
#     time.sleep(2)
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]"
#     )
#     time.sleep(2)
#     asset_details_open_and_close(driver)
#
#     try:
#         wclick(driver, "//button[normalize-space()='Map View']", timeout=3)
#         time.sleep(1)
#     except Exception:
#         pass
#     wclick(driver, "(//div[@role='combobox'])[1]")
#     time.sleep(2)
#     wclick(driver, "//li[normalize-space()='Phantom Health Care']")
#     time.sleep(2)
#     print("[OK] Phantom Health Care")
#
#     marker = "//div[@class='leaflet-marker-icon leaflet-zoom-animated leaflet-interactive']//*[name()='svg']"
#     js_click(driver, marker)
#     time.sleep(1)
#     js_click(driver, marker)
#     time.sleep(2)
#
#     wclick(driver, "//button[normalize-space()='Asset Details']")
#     time.sleep(2)
#     js_click(driver, "//a[@aria-label='Close popup']")
#     time.sleep(2)
#     print("[PASS] test_dashbord_workflo complete!")
#
#
# # ── Test 2: Side Button + 12H ─────────────────────────────────────────────────
# def test_side_button(driver):
#     login(driver)
#     time.sleep(2)
#     open_side_panel_and_row(driver)
#     open_template_tab(driver, "Environment Sensor Template")
#     click_time_button(driver, "12H")
#
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]"
#     )
#     time.sleep(3)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]"
#     )
#     time.sleep(5)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]"
#     )
#     time.sleep(3)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[4]"
#     )
#     time.sleep(5)
#     js_click(driver,
#         "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]"
#         "/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]"
#     )
#     time.sleep(2)
#     print("[PASS] test_side_button complete!")
#
#
# # ── Test 3: Environment Sensor — Humidity + Temperature + Tabular View ────────
# def test_humidity_temperature(driver):
#     """
#     Flow:
#     1. Login → Side Panel → Row 3
#     2. Environment Sensor Template → Detailed View
#     3. Humidity  → 1H/6H/12H/24H/7D → Download
#     4. Temperature → 1H/6H/12H/24H/7D → Download
#     5. Tabular View → 1 Hour/6 Hour/12 Hour/24 Hour/7 Days → Custom Date (20 din) → Download Excel
#     """
#     login(driver)
#     time.sleep(2)
#     open_side_panel_and_row(driver)
#     open_template_tab(driver, "Environment Sensor Template")
#
#     print("\n--- ENV: Parameters ---")
#     for param in ENV_PARAMETERS:
#         run_parameter_flow(driver, param, with_download=True)
#
#     print("\n--- ENV: Tabular View ---")
#     run_tabular_view(driver)
#
#     print("[PASS] test_humidity_temperature complete!")
#
#
# # ── Test 4: Energy Analytics — 10 parameters + View All + Tabular View ────────
# def test_energy_analytics(driver):
#     """
#     Flow:
#     1. Login → Side Panel → Row 3
#     2. Energy Analytics → Detailed View
#     3. First 5 parameters → 1H/6H/12H/24H/7D → Download each
#     4. 'View All Parameters →' click (MRI jaisa)
#     5. Remaining 5 parameters → 1H/6H/12H/24H/7D → Download each
#     6. Tabular View → 1 Hour/6 Hour/12 Hour/24 Hour/7 Days → Custom Date (20 din) → Download Excel
#     """
#     login(driver)
#     time.sleep(2)
#     open_side_panel_and_row(driver)
#     open_template_tab(driver, "Energy Analytics")
#
#     # ── First 5 parameters ─────────────────────────────────────────────────
#     print("\n--- ENERGY: First 5 Parameters ---")
#     for param in ENERGY_PARAMETERS_FIRST_5:
#         run_parameter_flow(driver, param, with_download=True)
#
#     # ── View All Parameters click ──────────────────────────────────────────
#     print("\n--- ENERGY: View All Parameters click karo ---")
#     scroll_parameter_panel_down(driver)
#     time.sleep(1)
#     click_view_all_parameters(driver)
#     scroll_parameter_panel_down(driver)
#     time.sleep(1)
#
#     # ── Remaining 5 parameters ─────────────────────────────────────────────
#     print("\n--- ENERGY: Remaining 5 Parameters ---")
#     for param in ENERGY_PARAMETERS_REMAINING_5:
#         run_parameter_flow(driver, param, with_download=True)
#
#     print("[OK] Saare 10 Energy parameters complete")
#
#     # ── Tabular View ───────────────────────────────────────────────────────
#     print("\n--- ENERGY: Tabular View ---")
#     run_tabular_view(driver)
#
#     print("[PASS] test_energy_analytics complete!")
#
#
# # ── Test 5: MRI Machine Template — 14 parameters + Tabular View ───────────────
# def test_mri_machine(driver):
#     """
#     Flow:
#     1. Login → Side Panel → Row 3
#     2. MRI Machine Template tab open (Detailed View)
#     3. First 5 parameters: click → 1H/6H/12H/24H/7D → Download
#     4. 'View All Parameters →' click (scroll panel bottom mein hoga)
#     5. Remaining 9 parameters: scroll karke click → 1H/6H/12H/24H/7D → Download
#     6. Tabular View switch:
#        - 1 Hour → 6 Hour → 12 Hour → 24 Hour → 7 Days → Custom Date
#        - Download Excel
#     """
#     login(driver)
#     time.sleep(2)
#     open_side_panel_and_row(driver)
#     open_template_tab(driver, "MRI Machine Template")
#
#     # ── Step 3: First 5 parameters ─────────────────────────────────────────
#     print("\n--- MRI: First 5 Parameters ---")
#     for param in MRI_PARAMETERS_FIRST_5:
#         run_parameter_flow(driver, param, with_download=True)
#
#     # ── Step 4: View All Parameters click ──────────────────────────────────
#     print("\n--- MRI: View All Parameters click karo ---")
#     # Pehle parameter panel scroll down karo
#     scroll_parameter_panel_down(driver)
#     time.sleep(1)
#     click_view_all_parameters(driver)
#
#     # Panel ab expand ho gaya — thoda scroll aur
#     scroll_parameter_panel_down(driver)
#     time.sleep(1)
#
#     # ── Step 5: Remaining 9 parameters ────────────────────────────────────
#     print("\n--- MRI: Remaining 9 Parameters ---")
#     for param in MRI_PARAMETERS_REMAINING_9:
#         run_parameter_flow(driver, param, with_download=True)
#
#     print("[OK] Saare 14 MRI parameters complete")
#
#     # ── Step 6: Tabular View ───────────────────────────────────────────────
#     print("\n--- MRI: Tabular View ---")
#     run_tabular_view(driver)
#
#     print("[PASS] test_mri_machine complete!")

















#########################################################################################################
import time
import pytest
from pages.dashboard_page import (
    DashboardPage,
    Loc,
    ENV_PARAMS,
    ENERGY_PARAMS,
    MRI_PARAMS,
    ENERGY_VIEW_ALL_AFTER,
    MRI_VIEW_ALL_AFTER,
)


# ══════════════════════════════════════════════════════════════════════════════
#  TEST 1 — Dashboard Workflow
# ══════════════════════════════════════════════════════════════════════════════
def test_dashbord_workflo(page):
    page.select_client("ramesh")

    page.click_marker(Loc.MARKER_1)
    page.asset_details_open_close()
    page.apply_filters()

    page.click_marker(Loc.MARKER_2)
    page.asset_details_open_close()

    page.click_filter_tab(2)
    page.click_filter_tab(1)
    page.asset_details_open_close()

    page.click_filter_tab(1)
    page.apply_filters()

    page.click_filter_tab(3)
    page.apply_filters()

    page.click_filter_tab(4)
    page.apply_filters()

    page.click_marker(Loc.MARKER_2)
    page.asset_details_open_close()

    page.select_site_combobox("Phantom Health Care")

    page.click_marker_svg()
    time.sleep(1)
    page.click_marker_svg()
    time.sleep(2)

    page.asset_details_open_close()
    print("[PASS] test_dashbord_workflo complete!")


# ══════════════════════════════════════════════════════════════════════════════
#  TEST 2 — Side Button + 12H Toggle
# ══════════════════════════════════════════════════════════════════════════════
def test_side_button(page):
    page.open_side_panel()
    page.open_template("Environment Sensor Template")
    page.click_time("12H")

    page.js_click(Loc.SIDE_TOGGLE, "Side toggle")
    time.sleep(3)
    page.js_click(Loc.SIDE_MAIN, "Side main")
    time.sleep(5)
    page.js_click(Loc.SIDE_TOGGLE, "Side toggle again")
    time.sleep(3)

    page.js_click(Loc.SIDE_BTN4, "btn4")
    time.sleep(5)

    page.js_click(Loc.SIDE_TOGGLE, "Side toggle final")
    time.sleep(2)
    print("[PASS] test_side_button complete!")


# ══════════════════════════════════════════════════════════════════════════════
#  TEST 3 — Environment Sensor
# ══════════════════════════════════════════════════════════════════════════════
def test_humidity_temperature(page):
    page.open_side_panel()
    page.open_template("Environment Sensor Template")

    print("\n--- ENV: Parameters ---")
    for param in ENV_PARAMS:
        page.param_flow(param, download=True)

    print("\n--- ENV: Tabular View ---")
    page.tabular_view()
    print("[PASS] test_humidity_temperature complete!")


# ══════════════════════════════════════════════════════════════════════════════
#  TEST 4 — Energy Analytics: 10 params + View All
# ══════════════════════════════════════════════════════════════════════════════
def test_energy_analytics(page):
    page.open_side_panel()
    page.open_template("Energy Analytics")

    print("\n--- ENERGY: params_with_view_all ---")
    page.params_with_view_all(
        params=ENERGY_PARAMS,
        view_all_after=ENERGY_VIEW_ALL_AFTER
    )

    print("\n--- ENERGY: Tabular View ---")
    page.tabular_view()
    print("[PASS] test_energy_analytics complete!")


# ══════════════════════════════════════════════════════════════════════════════
#  TEST 5 — MRI Machine: 14 params + View All
# ══════════════════════════════════════════════════════════════════════════════
def test_mri_machine(page):
    page.open_side_panel()
    page.open_template("MRI Machine Template")

    print("\n--- MRI: params_with_view_all ---")
    page.params_with_view_all(
        params=MRI_PARAMS,
        view_all_after=MRI_VIEW_ALL_AFTER
    )

    print("\n--- MRI: Tabular View ---")
    page.tabular_view()
    print("[PASS] test_mri_machine complete!")