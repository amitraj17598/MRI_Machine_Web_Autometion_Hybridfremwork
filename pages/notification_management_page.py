
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage


class NotificationManagementPage(BasePage):

    # ================================================================
    # LOCATORS — sabhi ek jagah
    # ================================================================

    # Navigation
    NAV_MENU = (By.XPATH, "//span[normalize-space()='Notification Management']")

    # Buttons
    ADD_RULE_BTN    = (By.XPATH, "//button[normalize-space()='Add Rule']")
    CREATE_RULE_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='Create Rule']")
    UPDATE_RULE_BTN = (By.XPATH, "//button[@type='submit' and normalize-space()='Update Rule']")
    DELETE_CONFIRM  = (By.XPATH, "//button[normalize-space()='Delete']")

    # Table Actions — pehli row
    EDIT_BTN   = (By.XPATH,
        "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
        "/div[2]/div[2]/div[1]/table[1]/tbody[1]/tr[1]/td[9]/div[1]"
        "/*[name()='svg'][1]/*[name()='path'][1]"
    )
    DELETE_BTN = (By.XPATH,
        "/html[1]/body[1]/div[1]/div[1]/div[2]/main[1]/div[1]/div[1]"
        "/div[2]/div[2]/div[1]/table[1]/tbody[1]/tr[1]/td[9]/div[1]"
        "/*[name()='svg'][2]"
    )

    # Form Inputs
    RULE_NAME_INPUT = (
        By.XPATH,
        "//input[@type='text' and @required "
        "and not(@aria-hidden='true') "
        "and not(@tabindex='-1')]"
    )
    VALUE_INPUT  = (By.XPATH, "//input[@type='number' and @placeholder='Value']")
    SEARCH_INPUT = (By.XPATH, "//input[@placeholder='Search rules...']")
    LISTBOX      = (By.XPATH, "//ul[@role='listbox']")

    # Create Form Dropdowns — aria-required='true'
    CREATE_DROPDOWN_XPATH = (
        "(//div["
        "@role='combobox' and "
        "@aria-haspopup='listbox' and "
        "@aria-required='true' and "
        "contains(@class,'MuiSelect-select') and "
        "contains(@class,'MuiSelect-outlined')"
        "])"
    )

    # Search Dropdowns — aria-required nahi hota
    SEARCH_DROPDOWN_XPATH = (
        "(//div["
        "@role='combobox' and "
        "@aria-haspopup='listbox' and "
        "not(@aria-required='true') and "
        "contains(@class,'MuiSelect-select') and "
        "contains(@class,'MuiSelect-outlined')"
        "])"
    )

    # ================================================================
    # PRIVATE HELPER METHODS
    # ================================================================

    def _set_input_value(self, locator, value: str):
        field = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", field
        )
        self.driver.execute_script(
            """
            var setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value').set;
            setter.call(arguments[0], arguments[1]);
            arguments[0].dispatchEvent(new Event('input',  { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            """,
            field, str(value),
        )

    def _wait_for_listbox_open(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.LISTBOX))
            time.sleep(0.8)
        except Exception:
            raise Exception("Listbox open nahi hua")

    def _get_text_from_li(self, el) -> str:
        return self.driver.execute_script(
            """
            var el = arguments[0], text = '';
            for (var i = 0; i < el.childNodes.length; i++) {
                if (el.childNodes[i].nodeType === 3)
                    text += el.childNodes[i].textContent;
            }
            return text.trim();
            """, el
        )

    def _get_all_listbox_options(self) -> list:
        options = []
        for div_index in [3, 4, 5, 2]:
            try:
                lis = self.driver.find_elements(
                    By.XPATH, f"/html/body/div[{div_index}]/div[3]/ul/li"
                )
                if lis:
                    for li in lis:
                        try:
                            text = self._get_text_from_li(li)
                            if text and li.is_displayed():
                                options.append((li, text))
                        except Exception:
                            continue
                    if options:
                        print(f"   🔍 div[{div_index}] se {len(options)} options mile")
                        return options
            except Exception:
                continue
        try:
            lis = self.driver.find_elements(By.XPATH, "//ul[@role='listbox']/li")
            for li in lis:
                try:
                    text = self._get_text_from_li(li)
                    if text and li.is_displayed():
                        options.append((li, text))
                except Exception:
                    continue
        except Exception:
            pass
        return options

    def _find_option_in_listbox(self, value):
        all_options = self._get_all_listbox_options()
        if not all_options:
            print(f"   ⚠️  Koi bhi option nahi mila listbox mein")
            return None
        if value is None:
            for el, text in all_options:
                if not text.lower().startswith("all "):
                    print(f"   🤖 AUTO select: '{text}'")
                    return el
            el, text = all_options[0]
            print(f"   🤖 AUTO select (only option): '{text}'")
            return el
        for el, text in all_options:
            if text == value:
                print(f"   ✅ Exact match: '{text}'")
                return el
        for el, text in all_options:
            if value.lower() in text.lower():
                print(f"   ✅ Partial match: '{text}'")
                return el
        available = [t for _, t in all_options]
        print(f"   ⚠️  '{value}' nahi mila. Available: {available}")
        return None

    def _click_option_with_fallback(self, value):
        option = self._find_option_in_listbox(value)
        if option is None:
            raise Exception(f"Option '{value}' nahi mila!")
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", option
        )
        time.sleep(0.3)
        try:
            ActionChains(self.driver).move_to_element(option).pause(0.3).click().perform()
            print(f"   ✅ Strategy 1 clicked")
            return
        except Exception as e:
            print(f"   ⚠️ Strategy 1 failed: {e}")
        try:
            self.driver.execute_script("arguments[0].click();", option)
            print(f"   ✅ Strategy 2 clicked")
            return
        except Exception as e:
            print(f"   ⚠️ Strategy 2 failed: {e}")
        try:
            text = self._get_text_from_li(option)
            xpath = f"//ul[@role='listbox']/li[normalize-space(text())='{text}']"
            self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath))).click()
            print(f"   ✅ Strategy 3 clicked")
            return
        except Exception as e:
            print(f"   ⚠️ Strategy 3 failed: {e}")
        try:
            self.driver.execute_script(
                """
                var el = arguments[0];
                ['mouseenter','mouseover','mousedown','mouseup','click'].forEach(function(evt) {
                    el.dispatchEvent(new MouseEvent(evt, {bubbles:true,cancelable:true,view:window}));
                });
                """, option,
            )
            print(f"   ✅ Strategy 4 clicked")
            return
        except Exception as e:
            raise Exception(f"Sabhi 4 strategies fail: {e}")

    def _select_dropdown(self, dropdown_xpath: str, index: int, value):
        xpath = f"{dropdown_xpath}[{index}]"
        dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", dropdown
        )
        time.sleep(0.8)
        for attempt in range(3):
            try:
                fresh = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
                ActionChains(self.driver).move_to_element(fresh).click().perform()
                break
            except Exception as e:
                if attempt == 2:
                    try:
                        fresh = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
                        self.driver.execute_script("arguments[0].click();", fresh)
                    except Exception:
                        raise Exception(f"Dropdown[{index}] open nahi hua: {e}")
                time.sleep(0.5)
        self._wait_for_listbox_open()
        self._click_option_with_fallback(value)
        try:
            self.wait.until(EC.invisibility_of_element_located(self.LISTBOX))
        except Exception:
            pass
        time.sleep(0.5)

    def _select_create_dropdown(self, index: int, value):
        print(f"   → Create dropdown[{index}] = '{value if value is not None else 'AUTO'}'")
        self._select_dropdown(self.CREATE_DROPDOWN_XPATH, index, value)

    def _select_search_dropdown(self, index: int, value):
        print(f"   → Search dropdown[{index}] = '{value if value is not None else 'AUTO'}'")
        self._select_dropdown(self.SEARCH_DROPDOWN_XPATH, index, value)

    # ================================================================
    # PUBLIC PAGE ACTIONS
    # ================================================================

    def navigate_to_management(self):
        menu = self.wait.until(EC.element_to_be_clickable(self.NAV_MENU))
        self.driver.execute_script("arguments[0].click();", menu)
        time.sleep(3)

    def create_new_rule(
        self,
        rule_name : str,
        site      : str,
        device    = None,
        template  : str = None,
        severity  : str = None,
        sensor    : str = None,
        operator  : str = None,
        val_num   = None,
    ):
        add_btn = self.wait.until(EC.element_to_be_clickable(self.ADD_RULE_BTN))
        self.driver.execute_script("arguments[0].click();", add_btn)
        time.sleep(3)
        self._set_input_value(self.RULE_NAME_INPUT, rule_name)
        time.sleep(0.5)
        self._select_create_dropdown(1, site)
        self._select_create_dropdown(2, device)
        self._select_create_dropdown(3, template)
        self._select_create_dropdown(4, severity)
        self._select_create_dropdown(5, sensor)
        self._select_create_dropdown(6, operator)
        self._set_input_value(self.VALUE_INPUT, str(val_num))
        submit = self.wait.until(EC.element_to_be_clickable(self.CREATE_RULE_BTN))
        self.driver.execute_script("arguments[0].click();", submit)
        time.sleep(5)

    def search_rule(
        self,
        site      : str,
        device    = None,
        template  : str = None,
        sensor    : str = None,
        severity  : str = None,
        rule_name : str = None,
    ):
        self._select_search_dropdown(1, site)
        self._select_search_dropdown(2, device)
        try:
            self._select_search_dropdown(3, template)
        except Exception:
            print("⚠️ Template dropdown skipped")
        try:
            self._select_search_dropdown(4, sensor)
            print("✅ Sensor dropdown working")
        except Exception:
            print("⚠️ Sensor dropdown skipped")
        try:
            self._select_search_dropdown(5, severity)
            print("✅ Severity dropdown working")
        except Exception:
            print("⚠️ Severity dropdown skipped")
        if rule_name:
            search = self.wait.until(EC.element_to_be_clickable(self.SEARCH_INPUT))
            search.clear()
            self._set_input_value(self.SEARCH_INPUT, rule_name)
            time.sleep(2)

    def search_by_name(self, rule_name: str):
        search = self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
        time.sleep(1)
        search.clear()
        time.sleep(0.3)
        self._set_input_value(self.SEARCH_INPUT, rule_name)
        time.sleep(3)
        print(f"   🔍 Name search: '{rule_name}'")
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//tbody/tr[1]")))
            print(f"   ✅ Table mein row mili — edit/delete ready")
        except Exception:
            print(f"   ⚠️ Table empty — '{rule_name}' exist karta hai kya?")

    def edit_rule(self, new_rule_name: str):
        try:
            # Wait karo phir seedha find_element().click() — path/svg pe JS click kaam nahi karta
            self.wait.until(EC.presence_of_element_located(self.EDIT_BTN))
            time.sleep(0.5)
            self.driver.find_element(*self.EDIT_BTN).click()
            print("   ✅ Edit button clicked")
        except Exception as e:
            raise Exception(f"❌ Edit button nahi mila: {e}")
        time.sleep(2)
        self._set_input_value(self.RULE_NAME_INPUT, new_rule_name)
        time.sleep(0.5)
        update_btn = self.wait.until(EC.element_to_be_clickable(self.UPDATE_RULE_BTN))
        self.driver.execute_script("arguments[0].click();", update_btn)
        time.sleep(3)

    def delete_rule(self):
        try:
            # Wait karo phir seedha find_element().click() — svg pe JS click kaam nahi karta
            self.wait.until(EC.presence_of_element_located(self.DELETE_BTN))
            time.sleep(0.5)
            self.driver.find_element(*self.DELETE_BTN).click()
            print("   ✅ Delete button clicked")
        except Exception as e:
            raise Exception(f"❌ Delete button nahi mila: {e}")
        time.sleep(1.5)
        # Confirm dialog
        confirm_btn = self.wait.until(EC.element_to_be_clickable(self.DELETE_CONFIRM))
        self.driver.find_element(*self.DELETE_CONFIRM).click()
        time.sleep(3)

    # ================================================================
    # VERIFICATION METHODS
    # ================================================================

    def verify_rule_exists(self, rule_name: str) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located((
                By.XPATH, f"//*[normalize-space(text())='{rule_name}']"
            )))
            return True
        except Exception:
            return False

    def verify_rule_deleted(self, rule_name: str) -> bool:
        try:
            self.wait.until(EC.invisibility_of_element_located((
                By.XPATH, f"//*[normalize-space(text())='{rule_name}']"
            )))
            return True
        except Exception:
            return False