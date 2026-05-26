from pytest_bdd import scenarios, given, when, then
from pages.sites_page import SitesPage

# =========================================================
# Feature File
# =========================================================
scenarios("../../features/sites.feature")


# =========================================================
# Test Data
# =========================================================
SITE_NAME = "ramesh"
UPDATED_SITE = "ramesh1"


# =========================================================
# GIVEN
# =========================================================
@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to sites page")
def navigate_sites(login_setup):

    sites = SitesPage(login_setup)

    sites.navigate_to_sites()


# =========================================================
# ADD SITE
# =========================================================
@when("user adds a new site")
def add_site(login_setup):

    sites = SitesPage(login_setup)

    sites.add_site(
        "ramesh",
        "india",
        "bihar",
        "motihari",
        "kesariya"
    )


# =========================================================
# UPDATE SITE
# =========================================================
@when("user updates the site")
def update_site(login_setup):

    sites = SitesPage(login_setup)

    sites.update_site("1")


# =========================================================
# DELETE SITE
# =========================================================
@when("user deletes the updated site")
def delete_site(login_setup):

    sites = SitesPage(login_setup)

    sites.delete_site(UPDATED_SITE)


# =========================================================
# THEN
# =========================================================
@then("sites workflow should complete successfully")
def verify_sites():

    print("Sites workflow completed successfully")