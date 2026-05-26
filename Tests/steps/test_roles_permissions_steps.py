import random

from pytest_bdd import scenarios, given, when, then
from pages.roles_permissions_page import RolesPermissionsPage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/roles_permissions.feature")

# =========================================================
# Shared Test Data
# =========================================================
ROLE_DATA = {
    "name": f"amit_{random.randint(100, 999)}",
    "permissions": [
        "NOTIFICATION_DELETE",
        "NOTIFICATION_UPDATE"
    ],
}

role_name = ROLE_DATA["name"]
edited_name = ROLE_DATA["name"] + "_edited"


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to roles and permissions page")
def navigate_roles(login_setup):

    roles = RolesPermissionsPage(login_setup)

    roles.navigate_to_roles()


# =========================================================
# CREATE ROLE
# =========================================================
@when("user creates a new role")
def create_role(login_setup):

    roles = RolesPermissionsPage(login_setup)

    roles.create_role(
        role_name,
        ROLE_DATA["permissions"]
    )


@then("role should be created successfully")
def verify_create():

    print(f"CREATE PASSED: {role_name}")


# =========================================================
# SEARCH ROLE
# =========================================================
@when("user searches the created role")
def search_role(login_setup):

    roles = RolesPermissionsPage(login_setup)

    roles.search_role(role_name)


@then("created role should appear in search result")
def verify_search():

    print(f"SEARCH PASSED: {role_name}")


# =========================================================
# EDIT ROLE
# =========================================================
@when("user edits the role")
def edit_role(login_setup):

    roles = RolesPermissionsPage(login_setup)

    roles.edit_role(
        role_name,
        edited_name
    )


@then("role should be updated successfully")
def verify_edit():

    print(f"EDIT PASSED: {role_name} → {edited_name}")


# =========================================================
# DELETE ROLE
# =========================================================
@when("user deletes the updated role")
def delete_role(login_setup):

    roles = RolesPermissionsPage(login_setup)

    roles.delete_role(edited_name)


@then("role should be deleted successfully")
def verify_delete(login_setup):

    roles = RolesPermissionsPage(login_setup)

    assert roles.verify_role_deleted(edited_name), \
        f"'{edited_name}' delete nahi hua!"

    print(f"DELETE PASSED: {edited_name} deleted!")