import random

from pytest_bdd import scenarios, given, when, then
from pages.notification_management_page import NotificationManagementPage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/notification_management.feature")

# =========================================================
# Shared Test Data
# =========================================================
RULE_DATA = {
    "site": "ramesh",
    "device": None,
    "template": "demo",
    "severity": "Warning",
    "sensor": "Compressor Status 1",
    "operator": "<=",
    "val_num": 19,
}

rule_name = f"Auto_Rule_{random.randint(1000,9999)}"
updated_name = f"Edited_Rule_{random.randint(1000,9999)}"


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to Notification Management page")
def navigate_notification(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    mgmt.navigate_to_management()


# =========================================================
# CREATE RULE
# =========================================================
@when("user creates a new notification rule")
def create_rule(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    mgmt.create_new_rule(
        rule_name=rule_name,
        site=RULE_DATA["site"],
        device=RULE_DATA["device"],
        template=RULE_DATA["template"],
        severity=RULE_DATA["severity"],
        sensor=RULE_DATA["sensor"],
        operator=RULE_DATA["operator"],
        val_num=RULE_DATA["val_num"],
    )


@then("notification rule should be created successfully")
def verify_create(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    assert mgmt.verify_rule_exists(rule_name)


# =========================================================
# SEARCH RULE
# =========================================================
@when("user searches the created notification rule")
def search_rule(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    mgmt.search_by_name(rule_name)


@then("created notification rule should appear in search result")
def verify_search(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    assert mgmt.verify_rule_exists(rule_name)


# =========================================================
# EDIT RULE
# =========================================================
@when("user edits the notification rule")
def edit_rule(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    mgmt.edit_rule(new_rule_name=updated_name)


@then("notification rule should be updated successfully")
def verify_edit(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    assert mgmt.verify_rule_exists(updated_name)


# =========================================================
# DELETE RULE
# =========================================================
@when("user deletes the updated notification rule")
def delete_rule(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    mgmt.search_by_name(updated_name)

    mgmt.delete_rule()


@then("notification rule should be deleted successfully")
def verify_delete(login_setup):

    mgmt = NotificationManagementPage(login_setup)

    assert mgmt.verify_rule_deleted(updated_name)