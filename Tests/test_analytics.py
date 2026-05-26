import pytest
from pages.analytics_page import AnalyticsPage


class TestAnalytics:
    # Test Data - Yahan se control kar sakte ho values
    SITE = "MRI Diagnosis center"
    DEVICE = "Demo Device"
    STAFF = "ramesh"
    STAFF_DEV = "Dev_1236"

    @pytest.mark.analytics
    def test_across_devices_verification(self, login_setup):
        """TC_01: Compare Across Devices + All Time Buttons verification."""
        # 1. Page Initialize karo
        analytics = AnalyticsPage(login_setup)

        # 2. Analytics URL par jao
        analytics.driver.get("http://103.192.198.186:8001/analytics")

        # 3. Across Devices module run karo (Dropdowns + Time Frames)
        analytics.test_across_devices_module(
            ps=self.SITE,
            pd=self.DEVICE,
            ss=self.STAFF,
            sd=self.STAFF_DEV
        )
        print("\n✅ TC_01: Across Devices Module Verified.")

    @pytest.mark.analytics
    def test_time_range_verification(self, login_setup):
        """TC_02: Compare Time Ranges + Parallel Hits (Range 1 & Range 2)."""
        # 1. Page Initialize karo
        analytics = AnalyticsPage(login_setup)

        # 2. Analytics URL par jao
        analytics.driver.get("http://103.192.198.186:8001/analytics")

        # 3. Parallel Time Range hit logic run karo
        analytics.verify_parallel_time_ranges(
            site=self.SITE,
            device=self.DEVICE
        )
        print("\n✅ TC_02: Parallel Time Range Hits Verified.")