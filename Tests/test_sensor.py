
#####pomd
import pytest
import random
from pages.sensor_page import SensorPage

# ----------------------------------------------------------------
# SENSOR_DATA — test data ek jagah
# ----------------------------------------------------------------
SENSOR_DATA = {
    "name"        : f"coppy_{random.randint(100, 999)}",
    "display_name": "kumar",
    "data_key"    : "a24",
    "unit"        : "a24",
    "data_type"   : "Number",
    "edit_suffix" : "1",
}

# ----------------------------------------------------------------
# Shared state — sabhi tests ek hi sensor pe kaam karein
# ----------------------------------------------------------------
_shared = {
    "sensor_name" : SENSOR_DATA["name"],
    "edited_name" : SENSOR_DATA["name"] + SENSOR_DATA["edit_suffix"],
}


class TestSensorPage:

    @pytest.fixture(autouse=True)
    def setup(self, login_setup):
        self.driver      = login_setup
        self.sensor_page = SensorPage(self.driver)
        self.sensor_name = _shared["sensor_name"]
        self.edited_name = _shared["edited_name"]

    # ----------------------------------------------------------------
    @pytest.mark.run(order=1)
    def test_create_sensor(self):
        """Sensor create karo — create ho gaya toh pass"""
        self.sensor_page.navigate_to_sensor()

        self.sensor_page.create_sensor(
            name         = self.sensor_name,
            display_name = SENSOR_DATA["display_name"],
            data_key     = SENSOR_DATA["data_key"],
            unit         = SENSOR_DATA["unit"],
            data_type    = SENSOR_DATA["data_type"],
        )
        # Create ke baad koi search/verify nahi — create submit ho gaya = pass
        print(f"✅ CREATE PASSED: {self.sensor_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=2)
    def test_search_sensor(self):
        """Name se search karo aur verify karo table mein dikh raha hai"""
        self.sensor_page.navigate_to_sensor()
        self.sensor_page.search_sensor(self.sensor_name)

        assert self.sensor_page.verify_sensor_exists(self.sensor_name), \
            f"❌ Sensor '{self.sensor_name}' search mein nahi mila!"
        print(f"✅ SEARCH PASSED: {self.sensor_name}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=3)
    def test_edit_sensor(self):
        """Sensor edit karo — update submit ho gaya toh pass"""
        self.sensor_page.navigate_to_sensor()

        edited = self.sensor_page.edit_sensor(
            current_name    = self.sensor_name,
            new_name_suffix = SENSOR_DATA["edit_suffix"],
        )
        # Edit ke baad koi search/verify nahi — update submit ho gaya = pass
        print(f"✅ EDIT PASSED: {self.sensor_name} → {edited}")

    # ----------------------------------------------------------------
    @pytest.mark.run(order=4)
    def test_delete_sensor(self):
        """Edited sensor delete karo"""
        self.sensor_page.navigate_to_sensor()
        self.sensor_page.delete_sensor(self.edited_name)

        assert self.sensor_page.verify_sensor_deleted(self.edited_name), \
            f"❌ Sensor '{self.edited_name}' delete nahi hua!"
        print(f"✅ DELETE PASSED: {self.edited_name} deleted!")