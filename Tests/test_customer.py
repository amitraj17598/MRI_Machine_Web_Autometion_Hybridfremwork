# import pytest
#
# from pages.customer_page import CustomerPage
#
#
# def test_add_customer(login_setup):
#
#     driver = login_setup
#     customer = CustomerPage(driver)
#
#     customer.open_customer_page()
#     customer.click_add()
#
#     data = {
#         "first_name": "Ram",
#         "last_name": "Rahim",
#         "mobile": "9522020706",
#         "email": f"ramesh{id(driver)}@gmail.com",
#         "country": "India",
#         "state": "Bihar",
#         "city": "Motihari",
#         "pincode": "845401",
#         "address": "Sarottar",
#         "password": "Secret@123"
#     }
#
#     customer.fill_form(data)
#     customer.submit_form()
#
#     # ✅ assertion
#     assert customer.find_element(customer.success_create_msg)
#
#
# def test_update_customer(login_setup):
#
#     driver = login_setup
#     customer = CustomerPage(driver)
#
#     customer.open_customer_page()
#     customer.click_edit_first_row()
#     customer.wait_for_edit_form()
#
#     customer.update_first_name("customer11")
#     customer.click_update()
#
#     # ✅ assertion
#     assert customer.find_element(customer.success_update_msg)
#
# @pytest.mark.sanity
# def test_delete_customer(login_setup):
#
#     driver = login_setup
#     customer = CustomerPage(driver)
#
#     customer.open_customer_page()
#
#     customer.click_delete_by_name("ram")
#
#     # ✅ wait for deletion
#     customer.wait.until(
#         lambda d: "ram" not in d.page_source
#     )

# letest virsion
# import pytest
# from pages.customer_page import CustomerPage
#
#
# @pytest.mark.sanity
# class TestCustomer:
#
#     def test_customer_crud_operations(self, login_setup):
#         # login_setup fixture automatically handles login and gives driver
#         customer = CustomerPage(login_setup)
#
#         # 1. Open Customer Module
#         customer.navigate_to_customer()
#
#         # 2. CREATE
#         user_data = {
#             "first_name": "Amit",
#             "last_name": "Raj",
#             "mobile": "9999999999",
#             "email": "amit@nexus.com",
#             "country": "India",
#             "state": "Bihar",
#             "city": "Motihari",
#             "pincode": "845401",
#             "address": "Test Address",
#             "password": "Secret@123"
#         }
#         customer.add_customer(user_data)
#
#         # 3. UPDATE
#         customer.update_customer("Amit Kumar")
#
#         # 4. DELETE
#         customer.delete_customer("Amit ")

    ##### modifiy for email

# import pytest
# import time
# from pages.customer_page import CustomerPage
#
#
# @pytest.mark.sanity
# class TestCustomer:
#
#     def test_customer_full_lifecycle(self, login_setup):
#         customer = CustomerPage(login_setup)
#
#         # unique_id generate kar rahe hain taaki har baar naya user bane
#         timestamp = str(int(time.time()))
#         target_email = f"testuser_{timestamp}@nexus.com"
#         target_name = f"User_{timestamp}"
#         updated_name = f"{target_name}_Updated"
#
#         # 1. Open Customer Module
#         customer.navigate_to_customer()
#
#         # 2. CREATE (Naya unique user banaya)
#         user_data = {
#             "first_name": target_name,
#             "last_name": "Automation",
#             "mobile": "9" + timestamp[:9],  # Dummy unique mobile
#             "email": target_email,
#             "country": "India",
#             "state": "Bihar",
#             "city": "Motihari",
#             "pincode": "845401",
#             "address": "Dynamic Street",
#             "password": "Password123"
#         }
#         customer.add_customer(user_data)
#         print(f"✅ User Created: {target_name}")
#
#         # 3. UPDATE (Usi user ko search karke edit kiya)
#         # Pehle search karo taaki wahi row upar aaye
#         customer.send_keys(customer.search_input, target_email)
#         time.sleep(2)
#
#         customer.update_customer(updated_name)
#         print(f"✅ User Updated to: {updated_name}")
#
#         # 4. DELETE (Updated naam se search karke delete kiya)
#         # Search box clear karke naya naam dalo
#         customer.delete_customer(updated_name)
#         print(f"✅ User Deleted: {updated_name}")

###dynamic for name
import pytest
import time
from pages.customer_page import CustomerPage


@pytest.mark.sanity
class TestCustomer:

    def test_customer_name_based_flow(self, login_setup):
        customer = CustomerPage(login_setup)

        # 1. Ek unique name generate karein (Example: Amit_171342)
        unique_id = str(int(time.time()))[-6:]
        new_user_name = f"Amit_{unique_id}"
        updated_user_name = f"{new_user_name}_Edited"

        # 2. Open Customer Module
        customer.navigate_to_customer()

        # 3. CREATE: Naya user banaya
        user_data = {
            "first_name": new_user_name,
            "last_name": "QA_Test",
            "mobile": "9876543210",
            "email": f"test_{unique_id}@mail.com",
            "country": "India",
            "state": "Bihar",
            "city": "Motihari",
            "pincode": "845401",
            "address": "Street 10",
            "password": "Password123"
        }
        customer.add_customer(user_data)
        print(f"✅ User Created: {new_user_name}")

        # 4. UPDATE: Banaye hue user ko search karke edit karein
        # Pehle search box mein wahi naam daalein jo abhi banaya hai
        customer.send_keys(customer.search_input, new_user_name)
        time.sleep(2)

        # Ab edit button click karke naam badal dein
        customer.update_customer(updated_user_name)
        print(f"✅ User Updated to: {updated_user_name}")

        # 5. DELETE: Ab updated naam ko search karke delete karein
        # Ye method automatically search karke delete confirm karega
        customer.delete_customer(updated_user_name)
        print(f"✅ User Deleted: {updated_user_name}")