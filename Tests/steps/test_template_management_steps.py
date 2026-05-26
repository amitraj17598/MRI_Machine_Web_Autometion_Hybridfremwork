from pytest_bdd import scenarios, given, when, then
from pages.template_management_page import TemplateManagementPage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/template_management.feature")


# =========================================================
# TEST DATA
# =========================================================
TEMPLATE_NAME = "Automation Template"

TEMPLATE_NAME_UPDATED = "Automation Template Updated"

DESCRIPTION = "Automation test for template management"

SENSOR = None


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to template management page")
def navigate_template(login_setup):

    page = TemplateManagementPage(login_setup)

    page.navigate_to()


# =========================================================
# CREATE TEMPLATE
# =========================================================
@when("user creates a new template")
def create_template(login_setup):

    page = TemplateManagementPage(login_setup)

    page.create_template(
        name=TEMPLATE_NAME,
        description=DESCRIPTION,
        sensor=SENSOR,
    )


@then("template should be created successfully")
def verify_create(login_setup):

    page = TemplateManagementPage(login_setup)

    page.search_by_name(TEMPLATE_NAME)

    assert page.is_template_visible(TEMPLATE_NAME), \
        f"Template '{TEMPLATE_NAME}' create hone ke baad nahi mila"


# =========================================================
# EDIT TEMPLATE
# =========================================================
@when("user edits the template")
def edit_template(login_setup):

    page = TemplateManagementPage(login_setup)

    page.search_by_name(TEMPLATE_NAME)

    page.edit_template(new_name=TEMPLATE_NAME_UPDATED)


@then("template should be updated successfully")
def verify_edit(login_setup):

    page = TemplateManagementPage(login_setup)

    page.search_by_name(TEMPLATE_NAME_UPDATED)

    assert page.is_template_visible(TEMPLATE_NAME_UPDATED), \
        f"Updated template '{TEMPLATE_NAME_UPDATED}' nahi mila"


# =========================================================
# DELETE TEMPLATE
# =========================================================
@when("user deletes the updated template")
def delete_template(login_setup):

    page = TemplateManagementPage(login_setup)

    page.search_by_name(TEMPLATE_NAME_UPDATED)

    page.delete_template()


@then("template should be deleted successfully")
def verify_delete(login_setup):

    page = TemplateManagementPage(login_setup)

    page.search_by_name(TEMPLATE_NAME_UPDATED)

    assert page.is_template_gone(TEMPLATE_NAME_UPDATED), \
        f"Template '{TEMPLATE_NAME_UPDATED}' delete nahi hua"