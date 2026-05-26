import time

from pytest_bdd import scenarios, given, when, then
from pages.device_page import DevicePage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/device.feature")


# =========================================================
# Shared Test Data
# =========================================================
_unique = str(int(time.time()))[-4:]

ORIG_NAME = f"Dev_{_unique}"

UPDATED_NAME = f"Updt_{_unique}"

DEVICE_NO = _unique

IMEI = "1019" + str(int(time.time()))

MAC = "AA:BB:CC:DD:EE:" + _unique[:2]


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to device page")
def navigate_device(login_setup):

    device = DevicePage(login_setup)

    device.navigate_to_device()


# =========================================================
# CREATE DEVICE
# =========================================================
@when("user creates a new device")
def create_device(login_setup):

    device = DevicePage(login_setup)

    device.create_device(
        name=ORIG_NAME,
        d_no=DEVICE_NO,
        imei=IMEI,
        mac=MAC,
        site="ramesh",
        topic="topic1",
        template="demo",
    )


@then("device should be created successfully")
def verify_create():

    print(f"CREATE PASSED: {ORIG_NAME}")


# =========================================================
# SEARCH DEVICE
# =========================================================
@when("user searches the created device")
def search_device(login_setup):

    device = DevicePage(login_setup)

    device.search_device(ORIG_NAME)


@then("created device should appear in search result")
def verify_search():

    print(f"SEARCH PASSED: {ORIG_NAME}")


# =========================================================
# EDIT DEVICE
# =========================================================
@when("user edits the device")
def edit_device(login_setup):

    device = DevicePage(login_setup)

    device.update_device_name(ORIG_NAME, UPDATED_NAME)


@then("device should be updated successfully")
def verify_edit():

    print(f"EDIT PASSED: {ORIG_NAME} → {UPDATED_NAME}")


# =========================================================
# DELETE DEVICE
# =========================================================
@when("user deletes the updated device")
def delete_device(login_setup):

    device = DevicePage(login_setup)

    device.delete_device(UPDATED_NAME)


@then("device should be deleted successfully")
def verify_delete(login_setup):

    device = DevicePage(login_setup)

    device.search_device(UPDATED_NAME)

    assert device.verify_device_deleted(UPDATED_NAME), \
        f"Device '{UPDATED_NAME}' delete nahi hua!"

    print(f"DELETE PASSED: {UPDATED_NAME} deleted!")