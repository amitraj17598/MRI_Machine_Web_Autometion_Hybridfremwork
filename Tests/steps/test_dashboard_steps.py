# steps/test_dashboard_steps.py

import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pages.dashboard_page import (
    DashboardPage, Loc,
    ENERGY_PARAMS, MRI_PARAMS, MRI_VIEW_ALL_AFTER,
)

# ── Feature file link ──────────────────────────────────────────────────────────
scenarios("../../features/dashboard.feature")


# ══════════════════════════════════════════════════════════════════════════════
#  GIVEN
# ══════════════════════════════════════════════════════════════════════════════

@given("user is logged in")
def user_logged_in(page):
    """Login conftest ke login_setup fixture se ho chuka hai."""
    print("[OK] User logged in")


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN  — Dashboard Map Workflow
# ══════════════════════════════════════════════════════════════════════════════

@when(parsers.parse('user selects client "{name}"'))
def select_client(page, name):
    page.select_client(name)


@when("user clicks marker 1")
def click_marker_1(page):
    page.click_marker(Loc.MARKER_1)


@when("user clicks marker 2")
def click_marker_2(page):
    page.click_marker(Loc.MARKER_2)


@when("user opens and closes asset details")
def asset_details(page):
    page.asset_details_open_close()


@when("user applies filters")
def apply_filters(page):
    page.apply_filters()


@when(parsers.parse("user clicks filter tab {n:d}"))
def click_filter_tab(page, n):
    page._js(Loc.FILTER_TAB(n), f"Filter tab {n}")
    page._wait(1)


@when(parsers.parse('user selects site "{name}" from combobox'))
def select_site_combobox(page, name):
    page.select_site_combobox(name)


@when("user clicks marker svg")
def click_marker_svg(page):
    page.click_marker_svg()


@when("user clicks asset details button")
def click_asset_btn(page):
    page._click(Loc.ASSET_BTN, "Asset btn")
    page._wait(2)


@when("user closes popup")
def close_popup(page):
    page._js(Loc.CLOSE_POPUP, "Close popup")
    page._wait(2)


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN  — Side Panel
# ══════════════════════════════════════════════════════════════════════════════

@when("user opens side panel and selects row 3")
def open_side_panel(page):
    page.open_side_panel()


@when(parsers.parse('user opens template "{name}"'))
def open_template(page, name):
    page.open_template(name)


@when("user toggles side panel")
def toggle_side_panel(page):
    page._js(Loc.SIDE_TOGGLE, "Toggle 1")
    page._wait(3)
    page._js(Loc.SIDE_MAIN,   "Main collapse")
    page._wait(5)
    page._js(Loc.SIDE_TOGGLE, "Toggle 2")
    page._wait(3)
    page._js(Loc.SIDE_BTN4,   "Side btn 4")
    page._wait(5)
    page._js(Loc.SIDE_TOGGLE, "Toggle 3")
    page._wait(2)


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN  — Chart time buttons
# ══════════════════════════════════════════════════════════════════════════════

@when(parsers.parse('user clicks chart time button "{label}"'))
def click_time_button(page, label):
    page.click_time(label)


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN  — Parameter flows
# ══════════════════════════════════════════════════════════════════════════════

@when(parsers.parse('user runs parameter flow for "{name}" without download'))
def param_flow_no_download(page, name):
    page.param_flow(name, download=False)


@when(parsers.parse('user runs parameter flow for "{name}" with download'))
def param_flow_with_download(page, name):
    page.param_flow(name, download=True)


@when("user runs all energy parameters with view all")
def energy_params_view_all(page):
    page.params_with_view_all(ENERGY_PARAMS, view_all_after=5)


@when("user runs all MRI parameters with view all")
def mri_params_view_all(page):
    page.params_with_view_all(MRI_PARAMS, view_all_after=MRI_VIEW_ALL_AFTER)


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN  — Tabular View
# ══════════════════════════════════════════════════════════════════════════════

@when("user runs tabular view")
def tabular_view(page):
    page.tabular_view()


# ══════════════════════════════════════════════════════════════════════════════
#  THEN
# ══════════════════════════════════════════════════════════════════════════════

@then("dashboard workflow is complete")
def dashboard_complete():
    print("[PASS] test_dashbord_workflo")


@then("side button test is complete")
def side_button_complete():
    print("[PASS] test_side_button")


@then("environment sensor test is complete")
def env_complete():
    print("[PASS] test_humidity_temperature")


@then("energy analytics test is complete")
def energy_complete():
    print("[PASS] test_energy_analytics")


@then("MRI machine test is complete")
def mri_complete():
    print("[PASS] test_mri_machine")