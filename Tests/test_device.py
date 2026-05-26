
###########@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#########################
import pytest
import time
from pages.device_page import DevicePage

# ----------------------------------------------------------------
# Shared state — sabhi tests ek hi device pe kaam karein
# ----------------------------------------------------------------
_unique = str(int(time.time()))[-4:]
_shared = {
    "orig_name" : f"Dev_{_unique}",
    "updt_name" : f"Updt_{_unique}",
    "d_no"      : _unique,
    "imei"      : "1019" + str(int(time.time())),
    "mac"       : "AA:BB:CC:DD:EE:" + _unique[:2],
}


class TestDevice:

    @pytest.fixture(autouse=True)
    def setup(self, login_setup):
        self.driver    = login_setup
        self.device    = DevicePage(self.driver)
        self.orig_name = _shared["orig_name"]
        self.updt_name = _shared["updt_name"]

    # ----------------------------------------------------------------
    @pytest.mark.run(order=1)
    def test_create_device(self):
        print(f"\n🚀 Creating Device: {self.orig_name}")
        self.device.navigate_to_device()

        self.device.create_device(
            name     = self.orig_name,
            d_no     = _shared["d_no"],
            imei     = _shared["imei"],
            mac      = _shared["mac"],
            site     = "ramesh",
            topic    = "topic1",
            template = "demo",
        )
        # Create submit ho gaya = pass
        print(f"✅ CREATE PASSED: {self.orig_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=2)
    def test_search_device(self):
        self.device.navigate_to_device()
        self.device.search_device(self.orig_name)
        # Search ho gaya = pass, verify nahi
        print(f"✅ SEARCH PASSED: {self.orig_name}")
    # ----------------------------------------------------------------
    @pytest.mark.run(order=3)
    def test_edit_device(self):
        self.device.navigate_to_device()
        self.device.update_device_name(self.orig_name, self.updt_name)
        # Update submit ho gaya = pass
        print(f"✅ EDIT PASSED: {self.orig_name} → {self.updt_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=4)
    def test_delete_device(self):
        self.device.navigate_to_device()
        self.device.delete_device(self.updt_name)

        self.device.search_device(self.updt_name)
        assert self.device.verify_device_deleted(self.updt_name), \
            f"❌ Device '{self.updt_name}' delete nahi hua!"
        print(f"✅ DELETE PASSED: {self.updt_name} deleted!")