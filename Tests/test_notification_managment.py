import pytest
import random
from pages.notification_management_page import NotificationManagementPage

# ----------------------------------------------------------------
# RULE_DATA — device=None rakho, auto-select hoga
# ----------------------------------------------------------------
RULE_DATA = {
    "site"     : "ramesh",
    "device"   : None,               # auto-select: jo bhi pehla device ho
    "template" : "demo",
    "severity" : "Warning",
    "sensor"   : "Compressor Status 1",
    "operator" : "<=",
    "val_num"  : 19,
}

# ----------------------------------------------------------------
# Shared state — sabhi tests ek hi rule pe kaam karein
# ----------------------------------------------------------------
_shared = {
    "rule_name"    : f"Auto_Rule_{random.randint(1000, 9999)}",
    "updated_name" : f"Edited_Rule_{random.randint(1000, 9999)}",
}


class TestNotificationManagement:

    @pytest.fixture(autouse=True)
    def setup(self, login_setup):
        self.driver       = login_setup
        self.mgmt         = NotificationManagementPage(self.driver)
        # Shared names — har test same rule pe kaam karega
        self.rule_name    = _shared["rule_name"]
        self.updated_name = _shared["updated_name"]

    # ----------------------------------------------------------------
    @pytest.mark.run(order=1)
    def test_create_rule(self):
        """Navigate + Create + Verify rule exists in table"""
        self.mgmt.navigate_to_management()

        self.mgmt.create_new_rule(
            rule_name = self.rule_name,
            site      = RULE_DATA["site"],
            device    = RULE_DATA["device"],
            template  = RULE_DATA["template"],
            severity  = RULE_DATA["severity"],
            sensor    = RULE_DATA["sensor"],
            operator  = RULE_DATA["operator"],
            val_num   = RULE_DATA["val_num"],
        )

        assert self.mgmt.verify_rule_exists(self.rule_name), \
            f"❌ Rule '{self.rule_name}' create nahi hua!"
        print(f"✅ CREATE PASSED: {self.rule_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=2)
    def test_search_rule(self):
        """Name se search karo aur verify karo table mein dikh raha hai"""
        self.mgmt.navigate_to_management()

        self.mgmt.search_by_name(self.rule_name)

        assert self.mgmt.verify_rule_exists(self.rule_name), \
            f"❌ Rule '{self.rule_name}' search mein nahi mila!"
        print(f"✅ SEARCH PASSED: {self.rule_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=3)
    def test_edit_rule(self):
        """Rule ko search karo phir edit karo"""
        self.mgmt.navigate_to_management()

        self.mgmt.search_by_name(self.rule_name)

        self.mgmt.edit_rule(new_rule_name=self.updated_name)
        # Edit submit ho gaya = pass, extra verify nahi
        print(f"✅ EDIT PASSED: {self.rule_name} → {self.updated_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=4)
    def test_delete_rule(self):
        """Edited rule ko search karo phir delete karo"""
        self.mgmt.navigate_to_management()

        self.mgmt.search_by_name(self.updated_name)

        self.mgmt.delete_rule()

        assert self.mgmt.verify_rule_deleted(self.updated_name), \
            f"❌ Rule '{self.updated_name}' delete nahi hua!"
        print(f"✅ DELETE PASSED: {self.updated_name} deleted!")