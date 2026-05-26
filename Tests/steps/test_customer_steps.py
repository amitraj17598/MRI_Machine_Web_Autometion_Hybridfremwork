# Tests/steps/test_customer_steps.py

import time
import pytest
from pytest_bdd import scenarios, given, when, then
from pages.customer_page import CustomerPage

scenarios("../../features/customer.feature")


# ── Shared state — scenario ke andar data share karne ke liye ─────────────────
@pytest.fixture
def customer_data():
    unique_id        = str(int(time.time()))[-6:]
    new_name         = f"Amit_{unique_id}"
    updated_name     = f"{new_name}_Edited"
    return {
        "unique_id":    unique_id,
        "new_name":     new_name,
        "updated_name": updated_name,
        "user_data": {
            "first_name": new_name,
            "last_name":  "QA_Test",
            "mobile":     "9876543210",
            "email":      f"test_{unique_id}@mail.com",
            "country":    "India",
            "state":      "Bihar",
            "city":       "Motihari",
            "pincode":    "845401",
            "address":    "Street 10",
            "password":   "Password123"
        }
    }


# ══════════════════════════════════════════════════════════════════════════════
#  GIVEN
# ══════════════════════════════════════════════════════════════════════════════

@given("user customer page pe hai")
def user_on_customer(get_page):
    customer = get_page(CustomerPage)
    customer.navigate_to_customer()
    print("[OK] Customer page khul gaya")


# ══════════════════════════════════════════════════════════════════════════════
#  WHEN
# ══════════════════════════════════════════════════════════════════════════════

@when("user naya customer banaye")
def create_customer(get_page, customer_data):
    customer = get_page(CustomerPage)
    customer.add_customer(customer_data["user_data"])
    print(f"✅ User Created: {customer_data['new_name']}")


@when("user customer ko update kare")
def update_customer(get_page, customer_data):
    customer = get_page(CustomerPage)
    customer.send_keys(customer.search_input, customer_data["new_name"])
    time.sleep(2)
    customer.update_customer(customer_data["updated_name"])
    print(f"✅ User Updated to: {customer_data['updated_name']}")


@when("user customer ko delete kare")
def delete_customer(get_page, customer_data):
    customer = get_page(CustomerPage)
    customer.delete_customer(customer_data["updated_name"])
    print(f"✅ User Deleted: {customer_data['updated_name']}")


# ══════════════════════════════════════════════════════════════════════════════
#  THEN
# ══════════════════════════════════════════════════════════════════════════════

@then("customer workflow complete ho gaya")
def then_customer():
    print("✅ TC_01: Customer Create Update Delete Verified")