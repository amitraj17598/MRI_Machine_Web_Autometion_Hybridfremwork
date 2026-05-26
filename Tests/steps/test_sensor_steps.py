import random

from pytest_bdd import scenarios, given, when, then
from pages.sensor_page import SensorPage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/sensor.feature")

# =========================================================
# Shared Test Data
# =========================================================
SENSOR_DATA = {
    "name": f"coppy_{random.randint(100, 999)}",
    "display_name": "kumar",
    "data_key": "a24",
    "unit": "a24",
    "data_type": "Number",
    "edit_suffix": "1",
}

sensor_name = SENSOR_DATA["name"]
edited_name = SENSOR_DATA["name"] + SENSOR_DATA["edit_suffix"]


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to sensor page")
def navigate_sensor(login_setup):

    sensor = SensorPage(login_setup)

    sensor.navigate_to_sensor()


# =========================================================
# CREATE SENSOR
# =========================================================
@when("user creates a new sensor")
def create_sensor(login_setup):

    sensor = SensorPage(login_setup)

    sensor.create_sensor(
        name=sensor_name,
        display_name=SENSOR_DATA["display_name"],
        data_key=SENSOR_DATA["data_key"],
        unit=SENSOR_DATA["unit"],
        data_type=SENSOR_DATA["data_type"],
    )


@then("sensor should be created successfully")
def verify_create():

    print(f"CREATE PASSED: {sensor_name}")


# =========================================================
# SEARCH SENSOR
# =========================================================
@when("user searches the created sensor")
def search_sensor(login_setup):

    sensor = SensorPage(login_setup)

    sensor.search_sensor(sensor_name)


@then("created sensor should appear in search result")
def verify_search(login_setup):

    sensor = SensorPage(login_setup)

    assert sensor.verify_sensor_exists(sensor_name), \
        f"Sensor '{sensor_name}' search mein nahi mila!"


# =========================================================
# EDIT SENSOR
# =========================================================
@when("user edits the sensor")
def edit_sensor(login_setup):

    sensor = SensorPage(login_setup)

    sensor.edit_sensor(
        current_name=sensor_name,
        new_name_suffix=SENSOR_DATA["edit_suffix"],
    )


@then("sensor should be updated successfully")
def verify_edit():

    print(f"EDIT PASSED: {sensor_name} → {edited_name}")


# =========================================================
# DELETE SENSOR
# =========================================================
@when("user deletes the updated sensor")
def delete_sensor(login_setup):

    sensor = SensorPage(login_setup)

    sensor.delete_sensor(edited_name)


@then("sensor should be deleted successfully")
def verify_delete(login_setup):

    sensor = SensorPage(login_setup)

    assert sensor.verify_sensor_deleted(edited_name), \
        f"Sensor '{edited_name}' delete nahi hua!"

    print(f"DELETE PASSED: {edited_name} deleted!")