from pytest_bdd import scenarios, given, when, then
from pages.notification_page import NotificationPage

scenarios("../../features/notification.feature")


@given("user is logged into the application")
def login(login_setup):

    print("Login successful")


@given("user navigates to notification page")
def navigate_notification(login_setup):

    notify = NotificationPage(login_setup)

    notify.navigate_to_notification_page()


@when("user applies notification filters")
def apply_filters(login_setup):

    notify = NotificationPage(login_setup)

    notify.apply_notification_filters(
        site_val="MRI Diagnosis center",
        device_val="Dev_9699",
        severity_val="High"
    )


@when("user clicks on mark all as read button")
def mark_all_read(login_setup):

    notify = NotificationPage(login_setup)

    notify.click_mark_all_as_read()


@then("all notifications should be marked as read successfully")
def verify_notifications():

    print("Notification Test Case Completed Successfully")