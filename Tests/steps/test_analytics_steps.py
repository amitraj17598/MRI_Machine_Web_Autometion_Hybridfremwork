# Tests/steps/test_analytics_steps.py

from pytest_bdd import scenarios, given, when, then, parsers
from pages.analytics_page import AnalyticsPage

scenarios("../../features/analytics.feature")

ANALYTICS_URL = "http://103.192.198.186:8001/analytics"


# ══════════════════════════════════════════════════════════════════════════════
#  GIVEN
# ══════════════════════════════════════════════════════════════════════════════

@given("user analytics page pe hai")
def user_on_analytics(get_page):
    analytics = get_page(AnalyticsPage)
    analytics.driver.get(ANALYTICS_URL)
    print("[OK] Analytics page khul gaya")


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN
# ══════════════════════════════════════════════════════════════════════════════

@when(parsers.parse(
    'user across devices module chalaye site "{ps}" device "{pd}" staff "{ss}" staff device "{sd}"'
))
def across_devices(get_page, ps, pd, ss, sd):
    analytics = get_page(AnalyticsPage)
    analytics.driver.get(ANALYTICS_URL)
    analytics.test_across_devices_module(ps=ps, pd=pd, ss=ss, sd=sd)


@when(parsers.parse(
    'user parallel time ranges verify kare site "{site}" device "{device}"'
))
def parallel_time_ranges(get_page, site, device):
    analytics = get_page(AnalyticsPage)
    analytics.driver.get(ANALYTICS_URL)
    analytics.verify_parallel_time_ranges(site=site, device=device)


# ══════════════════════════════════════════════════════════════════════════════
#  THEN
# ══════════════════════════════════════════════════════════════════════════════

@then("across devices module verified ho gaya")
def then_across_devices():
    print("✅ TC_01: Across Devices Module Verified")


@then("parallel time range verified ho gaya")
def then_parallel_time():
    print("✅ TC_02: Parallel Time Range Hits Verified")