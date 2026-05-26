
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage


# ================================================================
# LOCATORS  —  sirf yahan change karo, kahi aur nahi
# ================================================================
class Locators:

    # Navigation
    NAV_MENU            = (By.XPATH, "//span[normalize-space()='Template']")

    # Buttons
    ADD_TEMPLATE_BTN    = (By.XPATH, "//button[normalize-space()='Add Template']")
    CREATE_TEMPLATE_BTN = (By.XPATH, "//button[normalize-space()='Create Template']")
    UPDATE_TEMPLATE_BTN = (By.XPATH, "//button[normalize-space()='Update Template']")
    DELETE_CONFIRM_BTN  = (By.XPATH, "//button[normalize-space()='Delete']")

    # Form Inputs
    TEMPLATE_NAME_INPUT = (By.XPATH, "/html/body/div[2]/div[3]/div[1]/div[1]/div[1]/div[1]/div[1]/input[1]")
    DESCRIPTION_INPUT   = (By.XPATH, "/html/body/div[2]/div[3]/div[1]/div[1]/div[1]/div[2]/div[1]/input[1]")

    # Sensor Dropdown (MUI Autocomplete)
    SENSOR_INPUT        = (By.XPATH, "/html/body/div[2]/div[3]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/input[1]")
    SENSOR_CONTAINER    = (By.XPATH, "/html/body/div[2]/div[3]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]")

    # Search Bar — placeholder se dhundo, id dynamic hota hai
    SEARCH_INPUT        = (By.XPATH, "//input[contains(@placeholder,'Search') or contains(@placeholder,'search')]")

    # Table — pehli row ke action buttons
    ROW1_EDIT_BTN       = (By.XPATH, "//tbody/tr[1]/td[5]/div[1]/button[1]")
    ROW1_DELETE_BTN     = (By.XPATH, "//tbody/tr[1]/td[5]/div[1]/button[2]")
    ROW1                = (By.XPATH, "//tbody/tr[1]")

    # MUI Listbox
    LISTBOX             = (By.XPATH, "//ul[@role='listbox']")

    # Dialog — update/create ke baad band hota hai
    DIALOG              = (By.XPATH, "//div[@role='dialog']")

    # Dynamic — .format() se use karo
    TEXT_ANYWHERE       = "//*[normalize-space(text())='{value}']"


# ================================================================
# PAGE CLASS
# ================================================================
class TemplateManagementPage(BasePage):

    L = Locators

    # -------------------------------------------------------
    # NAVIGATION
    # -------------------------------------------------------

    def navigate_to(self):
        self.click(self.L.NAV_MENU)
        time.sleep(2)
        print("✅ Template Management page pe aa gaye")

    # -------------------------------------------------------
    # CRUD ACTIONS
    # -------------------------------------------------------

    def create_template(self, name: str, description: str = "", sensor=None):
        """
        Naya template create karo.
        sensor=None → pehla available option auto-select hoga.
        """
        self.click(self.L.ADD_TEMPLATE_BTN)
        time.sleep(2)
        print("🔓 Add Template dialog khula")

        self._react_input(self.L.TEMPLATE_NAME_INPUT, name)
        print(f"✏️  Name: '{name}'")

        if description:
            self._react_input(self.L.DESCRIPTION_INPUT, description)
            print(f"✏️  Description: '{description}'")

        self._dropdown_select(
            input_loc=self.L.SENSOR_INPUT,
            container_loc=self.L.SENSOR_CONTAINER,
            value=sensor,
        )

        self.click(self.L.CREATE_TEMPLATE_BTN)

        # Dialog band hone ka wait
        try:
            self.wait.until(EC.invisibility_of_element_located(self.L.DIALOG))
        except Exception:
            pass
        time.sleep(3)
        print(f"✅ Template '{name}' create kiya")

    def search_by_name(self, name: str):
        """
        Search bar clear karke naya naam type karo.
        React state bhi update hogi JS setter se.
        Table debounce + render ke liye 3s wait.
        """
        search = self.wait.until(EC.visibility_of_element_located(self.L.SEARCH_INPUT))

        # Step 1 — JS se clear karo (React state update)
        self.driver.execute_script(
            """
            var setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(arguments[0], '');
            arguments[0].dispatchEvent(new Event('input',  {bubbles: true}));
            arguments[0].dispatchEvent(new Event('change', {bubbles: true}));
            """,
            search,
        )
        time.sleep(0.5)

        # Step 2 — naya value type karo
        search.send_keys(name)
        time.sleep(3)  # debounce + table re-render
        print(f"🔍 Search: '{name}'")

    def edit_template(self, new_name: str):
        """
        Table ki pehli row edit karo.
        FIX: Dialog band hone + extra buffer wait added.
        """
        edit_btn = self.wait.until(EC.element_to_be_clickable(self.L.ROW1_EDIT_BTN))
        edit_btn.click()
        time.sleep(2)

        self._react_input(self.L.TEMPLATE_NAME_INPUT, new_name)
        self.click(self.L.UPDATE_TEMPLATE_BTN)

        # ✅ FIX 1: Dialog band hone ka wait — API call complete signal
        try:
            self.wait.until(EC.invisibility_of_element_located(self.L.DIALOG))
            print("✅ Dialog band ho gaya")
        except Exception:
            print("⚠️  Dialog wait timeout — aage chalte hain")

        # ✅ FIX 2: Extra buffer — server DB update + table re-render
        time.sleep(4)

        print(f"✅ Template renamed: '{new_name}'")

    def delete_template(self):
        """Table ki pehli row delete karo"""
        delete_btn = self.wait.until(EC.element_to_be_clickable(self.L.ROW1_DELETE_BTN))
        delete_btn.click()
        time.sleep(1)

        self.click(self.L.DELETE_CONFIRM_BTN)

        # Dialog band hone ka wait
        try:
            self.wait.until(EC.invisibility_of_element_located(self.L.DIALOG))
        except Exception:
            pass
        time.sleep(3)
        print("✅ Template deleted")

    # -------------------------------------------------------
    # VERIFICATIONS
    # -------------------------------------------------------

    def is_template_visible(self, name: str) -> bool:
        """
        Table mein naam dhundo.
        ✅ FIX: 3 retries with 2s gap — slow API response handle karta hai.
        """
        xpath = self.L.TEXT_ANYWHERE.format(value=name)

        for attempt in range(3):
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
                print(f"✅ '{name}' table mein mila (attempt {attempt + 1})")
                return True
            except Exception:
                if attempt < 2:
                    print(f"⏳ Attempt {attempt + 1}: nahi mila, 2s baad retry...")
                    time.sleep(2)

        print(f"❌ '{name}' table mein nahi mila")
        return False

    def is_template_gone(self, name: str) -> bool:
        xpath = self.L.TEXT_ANYWHERE.format(value=name)
        try:
            self.wait.until(EC.invisibility_of_element_located((By.XPATH, xpath)))
            print(f"✅ '{name}' table se hat gaya")
            return True
        except Exception:
            print(f"❌ '{name}' abhi bhi dikh raha hai")
            return False

    def is_add_button_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.L.ADD_TEMPLATE_BTN))
            return True
        except Exception:
            return False

    def is_edit_button_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.L.ROW1_EDIT_BTN))
            return True
        except Exception:
            return False

    def is_delete_button_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.L.ROW1_DELETE_BTN))
            return True
        except Exception:
            return False

    # -------------------------------------------------------
    # PRIVATE HELPERS
    # -------------------------------------------------------

    def _react_input(self, locator, value: str):
        """
        React controlled input ke liye JS setter.
        BasePage.send_keys() React state update nahi karta.
        """
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", el
        )
        self.driver.execute_script(
            """
            var setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(arguments[0], arguments[1]);
            arguments[0].dispatchEvent(new Event('input',  {bubbles: true}));
            arguments[0].dispatchEvent(new Event('change', {bubbles: true}));
            """,
            el, str(value),
        )

    def _dropdown_select(self, input_loc, container_loc, value):
        """
        MUI Autocomplete dropdown kholo aur option select karo.
        value=None → pehla valid option auto-select.
        """
        inp = self.wait.until(EC.element_to_be_clickable(input_loc))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", inp
        )
        inp.click()
        time.sleep(0.5)

        container = self.wait.until(EC.element_to_be_clickable(container_loc))
        self.driver.execute_script("arguments[0].click();", container)

        self.wait.until(EC.visibility_of_element_located(self.L.LISTBOX))
        time.sleep(0.5)

        option = self._find_option(value)
        self._option_click(option)

        try:
            self.wait.until(EC.invisibility_of_element_located(self.L.LISTBOX))
        except Exception:
            pass
        time.sleep(0.3)

    def _find_option(self, value):
        """
        Listbox se matching li element return karo.
        value=None → pehla non-'All' option auto-select.
        """
        options = self._get_listbox_options()

        if not options:
            raise Exception("❌ Listbox mein koi option nahi mila")

        if value is None:
            for el, text in options:
                if not text.lower().startswith("all "):
                    print(f"🤖 Auto-select: '{text}'")
                    return el
            print(f"🤖 Auto-select (only): '{options[0][1]}'")
            return options[0][0]

        for el, text in options:
            if text == value:
                print(f"✅ Exact match: '{text}'")
                return el

        for el, text in options:
            if value.lower() in text.lower():
                print(f"✅ Partial match: '{text}'")
                return el

        available = [t for _, t in options]
        raise Exception(f"❌ '{value}' nahi mila. Available: {available}")

    def _get_listbox_options(self) -> list:
        """
        MUI Portal ke li elements collect karo.
        Portal div index vary karta hai — 2 se 5 tak try karo.
        """
        for div_idx in [3, 4, 5, 2]:
            try:
                lis = self.driver.find_elements(
                    By.XPATH, f"/html/body/div[{div_idx}]/div[3]/ul/li"
                )
                result = [
                    (li, self._li_text(li))
                    for li in lis
                    if li.is_displayed() and self._li_text(li)
                ]
                if result:
                    print(f"🔍 div[{div_idx}] se {len(result)} options mile")
                    return result
            except Exception:
                continue

        return [
            (li, self._li_text(li))
            for li in self.driver.find_elements(By.XPATH, "//ul[@role='listbox']/li")
            if li.is_displayed() and self._li_text(li)
        ]

    def _li_text(self, el) -> str:
        """Sirf direct text node lo — MuiTouchRipple child span ignore"""
        return self.driver.execute_script(
            """
            var text = '';
            arguments[0].childNodes.forEach(function(n) {
                if (n.nodeType === 3) text += n.textContent;
            });
            return text.trim();
            """,
            el,
        )

    def _option_click(self, el):
        """
        Option click — 3 strategies:
        1. Direct click   2. ActionChains   3. JS mouse events
        """
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", el
        )
        time.sleep(0.2)

        try:
            el.click()
            return
        except Exception:
            pass

        try:
            ActionChains(self.driver).move_to_element(el).pause(0.2).click().perform()
            return
        except Exception:
            pass

        self.driver.execute_script(
            """
            ['mouseenter','mouseover','mousedown','mouseup','click'].forEach(function(e) {
                arguments[0].dispatchEvent(
                    new MouseEvent(e, {bubbles:true, cancelable:true, view:window})
                );
            });
            """,
            el,
        )