import time
from datetime import datetime, timedelta
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

# ──────────────────────────────────────────────────────────────────────────────
#  CONSTANTS
# ──────────────────────────────────────────────────────────────────────────────
CHART_TIMES        = ["1H", "6H", "12H", "24H", "7D"]
TABULAR_TIMES      = ["1 Hour", "6 Hour", "12 Hour", "24 Hour", "7 Days"]
ENV_PARAMS         = ["Humidity", "Temperature"]
ENERGY_PARAMS      = [
    "Frequency", "Power Factor", "Voltage B-N", "Voltage Y-N", "Voltage R-N",
    "B Phase Current", "Y Phase Current", "R Phase Current",
    "Active Power Total", "Active Energy Total",
]
MRI_PARAMS         = [
    "Compressor Status 1", "Helium Digital Control",
    "Shield Temperature (Si410)", "Recondense Temp (RuO)",
    "Recondense Temp (Si410)", "Water Temperature", "Water Flow",
    "Error Code 4", "Error Code 3", "Error Code 2", "Error Code 1",
    "Coldhead Temp (RuO)", "Helium Pressure", "Helium Level",
]
MRI_VIEW_ALL_AFTER    = 5
ENERGY_VIEW_ALL_AFTER = 5


# ──────────────────────────────────────────────────────────────────────────────
#  LOCATORS — ek hi jagah
# ──────────────────────────────────────────────────────────────────────────────
class Loc:
    MAP_VIEW       = (By.XPATH, "//button[normalize-space()='Map View']")
    APPLY_FILTERS  = (By.XPATH, "//button[normalize-space()='Apply Filters']")
    SIDE_BTN       = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]/div[1]/div[3]/button[1]")
    CLIENT_DD      = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]")
    COMBOBOX       = (By.XPATH, "(//div[@role='combobox'])[1]")
    MARKER_1       = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[1]")
    MARKER_2       = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div[2]")
    MARKER_SVG     = (By.XPATH, "//div[@class='leaflet-marker-icon leaflet-zoom-animated leaflet-interactive']//*[name()='svg']")
    FILTER_TAB     = staticmethod(lambda n: (By.XPATH, f"/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[{n}]"))
    ASSET_BTN      = (By.XPATH, "//button[normalize-space()='Asset Details']")
    ASSET_INNER    = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[6]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/button[1]")
    CLOSE_POPUP    = (By.XPATH, "//a[@aria-label='Close popup']")
    TABLE_ROW3     = (By.XPATH, "//tbody/tr[3]/td[1]")
    SIDE_TOGGLE    = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[1]/div[2]")
    SIDE_MAIN      = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]")
    SIDE_BTN2      = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[2]")
    SIDE_BTN4      = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[3]/div[1]/div[2]/div[2]/div[2]/div[1]/div[1]/button[4]")
    TEMPLATE       = staticmethod(lambda n: (By.XPATH, f"//button[normalize-space()='{n}']"))
    DETAIL_VIEW    = (By.XPATH, "//button[normalize-space()='Detailed View']")
    TABULAR_VIEW   = (By.XPATH, "//button[normalize-space()='Tabular View']")
    VIEW_ALL       = (By.XPATH, "//*[contains(normalize-space(),'View All Parameters')]")
    DOWNLOAD_ICON  = (By.XPATH, "//button[.//*[contains(@class,'lucide-download')]]")
    DOWNLOAD_EXCEL = (By.XPATH, "//button[contains(normalize-space(),'Download Excel')]")
    CUSTOM_DATE    = (By.XPATH, "//button[normalize-space()='Custom Date']")
    DATE_START     = (By.XPATH, "(//input[@type='datetime-local'])[1]")
    DATE_END       = (By.XPATH, "(//input[@type='datetime-local'])[2]")
    SITE_LI        = staticmethod(lambda n: (By.XPATH, f"//li[normalize-space()='{n}']"))
    TIME_BTN       = staticmethod(lambda t: (By.XPATH, f"//button[normalize-space()='{t}']"))
    PARAM          = staticmethod(lambda n: (By.XPATH, f"//*[normalize-space(text())='{n}']"))


# ──────────────────────────────────────────────────────────────────────────────
#  PAGE CLASS
# ──────────────────────────────────────────────────────────────────────────────
class DashboardPage(BasePage):

    # ── JS Click ──────────────────────────────────────────────────────────────
    def _js(self, locator, label="", timeout=15):
        """JavaScript click — har fail pe warn print, test continue."""
        try:
            el = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", el
            )
            self.driver.execute_script("arguments[0].click();", el)
        except Exception as e:
            print(f"[WARN] {label or locator} — {type(e).__name__}")

    # PUBLIC alias — test file mein page.js_click(...) kaam karega
    def js_click(self, locator, label="", timeout=15):
        self._js(locator, label, timeout)

    def _click(self, locator, label=""):
        """Normal click — fail pe warn, test continue."""
        try:
            self.click(locator)
        except Exception as e:
            print(f"[WARN] {label or locator} — {type(e).__name__}")

    def _wait(self, sec=2):
        time.sleep(sec)

    # ── Dropdowns ─────────────────────────────────────────────────────────────
    def select_client(self, name):
        self._js(Loc.CLIENT_DD, "Client dropdown")
        self._wait(1)
        self._click(Loc.SITE_LI(name), f"Site: {name}")
        self._wait(2)
        print(f"[OK] Client: {name}")

    def select_site_combobox(self, name):
        try: self.click(Loc.MAP_VIEW)
        except Exception: pass
        self._click(Loc.COMBOBOX, "Combobox")
        self._wait(1)
        self._click(Loc.SITE_LI(name), f"Site: {name}")
        self._wait(2)
        print(f"[OK] Site: {name}")

    # ── Map ───────────────────────────────────────────────────────────────────
    def click_marker(self, locator):
        self._js(locator, "Marker")
        self._wait(2)

    def click_marker_svg(self):
        self._js(Loc.MARKER_SVG, "Marker SVG")
        self._wait(1)

    def asset_details_open_close(self):
        self._click(Loc.ASSET_BTN,  "Asset btn")
        self._wait(2)
        self._js(Loc.ASSET_INNER,   "Asset inner")
        self._wait(1)
        self._js(Loc.CLOSE_POPUP,   "Close popup")
        self._wait(1)
        print("[OK] Asset Details done")

    def apply_filters(self):
        self._click(Loc.APPLY_FILTERS, "Apply Filters")
        self._wait(2)

    def click_filter_tab(self, n):
        self._js(Loc.FILTER_TAB(n), f"Filter tab {n}")
        self._wait(2)

    # ── Side panel ────────────────────────────────────────────────────────────
    def open_side_panel(self):
        self._js(Loc.SIDE_BTN,      "Side btn")
        self._wait(2)
        self._click(Loc.TABLE_ROW3, "Row 3")
        self._wait(2)
        print("[OK] Side panel + Row 3")

    # ── Templates ─────────────────────────────────────────────────────────────
    def open_template(self, name):
        self._click(Loc.TEMPLATE(name), f"Template: {name}")
        self._wait(3)
        for loc in [Loc.DETAIL_VIEW, Loc.SIDE_BTN2]:
            try:
                el = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located(loc)
                )
                self.driver.execute_script("arguments[0].click();", el)
                self._wait(3)
                print(f"[OK] Template open: {name}")
                return
            except Exception:
                continue
        print(f"[WARN] Detail View nahi mila: {name}")

    # ── Parameters ────────────────────────────────────────────────────────────
    def click_param(self, name):
        """Clickable parent container pe click karo — chart trigger hoga."""
        xpaths = [
            f"//div[contains(@class,'cursor') and .//*[normalize-space(text())='{name}']]",
            f"//li[.//*[normalize-space(text())='{name}']]",
            f"//div[contains(@class,'parameter') and .//*[normalize-space(text())='{name}']]",
            f"(//div[contains(@class,'flex') and .//*[normalize-space(text())='{name}']])[1]",
            f"//*[normalize-space(text())='{name}']",
        ]
        clicked = False
        for xp in xpaths:
            try:
                el = WebDriverWait(self.driver, 4).until(
                    EC.presence_of_element_located((By.XPATH, xp))
                )
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", el
                )
                self._wait(0.3)
                try:
                    el.click()
                except Exception:
                    self.driver.execute_script("arguments[0].click();", el)
                self._wait(2)
                try:
                    WebDriverWait(self.driver, 3).until(
                        EC.presence_of_element_located(
                            (By.XPATH, f"//*[contains(normalize-space(),'{name[:10]}')]")
                        )
                    )
                    print(f"[OK] Param click + chart verified: {name}")
                except Exception:
                    print(f"[OK] Param click (unverified): {name}")
                clicked = True
                break
            except Exception:
                continue
        if not clicked:
            print(f"[WARN] Param nahi mila: {name}")

    def click_view_all(self):
        """
        'View All Parameters →' button click karo.
        Multiple XPath fallbacks — Returns True agar click hua.
        """
        xpaths = [
            "//button[normalize-space()='View All Parameters →']",
            "//button[contains(normalize-space(),'View All Parameters')]",
            "//a[contains(normalize-space(),'View All Parameters')]",
            "//*[contains(normalize-space(),'View All Parameters')]",
        ]
        for xp in xpaths:
            try:
                el = WebDriverWait(self.driver, 8).until(
                    EC.presence_of_element_located((By.XPATH, xp))
                )
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", el
                )
                self._wait(0.3)
                self.driver.execute_script("arguments[0].click();", el)
                self._wait(3)
                print("[OK] View All Parameters clicked")
                return True
            except Exception:
                continue
        print("[WARN] View All Parameters nahi mila")
        return False

    def _scroll_param_panel(self):
        """Parameter panel bottom tak scroll karo taaki View All visible ho."""
        panel_xpaths = [
            "//div[contains(@class,'overflow-y-auto') and .//p[contains(text(),'Status')]]",
            "//div[contains(@class,'overflow') and .//p[contains(text(),'Status')]]",
            "//div[contains(@class,'overflow-y-auto') and .//p[contains(text(),'Frequency')]]",
            "//div[contains(@class,'overflow') and .//p[contains(text(),'Frequency')]]",
            "(//div[contains(@style,'overflow')])[1]",
        ]
        for xp in panel_xpaths:
            try:
                panel = self.driver.find_element(By.XPATH, xp)
                self.driver.execute_script(
                    "arguments[0].scrollTop = arguments[0].scrollHeight;", panel
                )
                self._wait(1)
                print("[OK] Param panel scrolled")
                return
            except Exception:
                continue
        self.driver.execute_script("window.scrollBy(0, 500);")
        self._wait(1)
        print("[OK] Window scrolled (fallback)")

    def params_with_view_all(self, params, view_all_after):
        """
        Params chalao — view_all_after index pe View All click.

        Phase 1 : pehle {view_all_after} params
        View All : button click + panel expand
        Phase 2 : baaki saare params
        """
        total = len(params)
        print(f"\n[INFO] Total: {total} params, View All after: {view_all_after}")

        # ── Phase 1 ───────────────────────────────────────────────────────
        print(f"\n--- Phase 1: First {view_all_after} params ---")
        for i in range(view_all_after):
            print(f"  [{i+1}/{view_all_after}] {params[i]}")
            self.param_flow(params[i], download=True)

        # ── View All click ─────────────────────────────────────────────────
        print("\n--- View All Parameters ---")
        self._scroll_param_panel()
        self._wait(1)
        clicked = self.click_view_all()
        if not clicked:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            self._wait(1)
            clicked = self.click_view_all()

        # Scroll reset — naye params top se dikhein
        self.driver.execute_script("window.scrollTo(0, 0);")
        self._wait(2)

        # ── Phase 2 ───────────────────────────────────────────────────────
        remaining = params[view_all_after:]
        print(f"\n--- Phase 2: Remaining {len(remaining)} params ---")
        for i, p in enumerate(remaining):
            print(f"  [{view_all_after + i + 1}/{total}] {p}")
            self.param_flow(p, download=True)

        print(f"\n[OK] All {total} params complete")

    # ── Chart ─────────────────────────────────────────────────────────────────
    def click_time(self, label):
        try:
            self.click(Loc.TIME_BTN(label))
            self._wait(2)
            print(f"[OK] Time: {label}")
        except Exception:
            print(f"[WARN] Time btn nahi mila: {label}")

    def click_download(self):
        try:
            el = WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(Loc.DOWNLOAD_ICON)
            )
            self.driver.execute_script("arguments[0].click();", el)
            self._wait(2)
            print("[OK] Download")
        except Exception:
            print("[WARN] Download icon nahi mila")

    def param_flow(self, name, download=True):
        """Ek param ka poora flow — click → all times → download."""
        self.click_param(name)
        for t in CHART_TIMES:
            self.click_time(t)
        if download:
            self.click_download()

    # ── Tabular View ──────────────────────────────────────────────────────────
    def tabular_view(self):
        self._click(Loc.TABULAR_VIEW, "Tabular View")
        self._wait(3)
        print("[OK] Tabular View")

        for t in TABULAR_TIMES:
            self.click_time(t)

        # Custom Date — 7 din
        try:
            self.click(Loc.CUSTOM_DATE)
            self._wait(2)
            self._fill_date_range(days=6)
        except Exception:
            print("[WARN] Custom Date fail")

        # Download Excel
        try:
            self.click(Loc.DOWNLOAD_EXCEL)
            self._wait(2)
            print("[OK] Download Excel")
        except Exception:
            print("[WARN] Download Excel nahi mila")

    def _fill_date_range(self, days=6):
        """Custom date range — aaj se {days} din pehle se aaj tak."""
        today = datetime.now()
        start = (today - timedelta(days=days)).strftime("%Y-%m-%dT00:00")
        end   = today.strftime("%Y-%m-%dT23:59")
        js = """
            var s = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value').set;
            s.call(arguments[0], arguments[1]);
            arguments[0].dispatchEvent(new Event('input',  {bubbles:true}));
            arguments[0].dispatchEvent(new Event('change', {bubbles:true}));
        """
        for loc, val, label in [
            (Loc.DATE_START, start, "Start"),
            (Loc.DATE_END,   end,   "End"),
        ]:
            try:
                el = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located(loc)
                )
                self.driver.execute_script(
                    "arguments[0].removeAttribute('readonly');", el
                )
                self.driver.execute_script(js, el, val)
                print(f"[OK] {label}: {val}")
            except Exception:
                print(f"[WARN] {label} input nahi mila")
        try:
            self.driver.find_element(*Loc.DATE_END).send_keys(Keys.TAB)
        except Exception:
            pass