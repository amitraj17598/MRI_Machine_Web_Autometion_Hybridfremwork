import pytest
import time
from pages.notification_page import NotificationPage  # ✅ Sahi import check karo


class TestNotification:

    @pytest.mark.notification
    def test_alert_notifications(self, login_setup):
        """TC_03: Alert Notification Filters and Mark All Read test."""
        # login_setup se driver mil raha hai
        self.driver = login_setup

        # ✅ Class ka naam 'N' aur 'P' capital hona chahiye (NotificationPage)
        notify = NotificationPage(self.driver)

        # 1. Sidebar se page par jao
        notify.navigate_to_notification_page()
        time.sleep(2)

        # 2. Filters apply karo (Site, Device, Severity)
        # Dhayan rakhna ki ye values dropdown list mein honi chahiye
        notify.apply_notification_filters(
            site_val="MRI Diagnosis center",
            device_val="Dev_9699",
            severity_val="High"
        )

        # 3. Mark all read click karo
        notify.click_mark_all_as_read()

        print("\n✅ Notification Test Case Completed Successfully")


