
import pytest
from pages.sites_page import SitesPage


@pytest.mark.sanity
class TestSites:

    def test_complete_sites_workflow(self, login_setup):
        # login_setup fixture se driver aur login pehle hi ho chuka hai
        sites = SitesPage(login_setup)

        # 1. Navigate to Sites
        sites.navigate_to_sites()

        # 2. Add Site
        sites.add_site("ramesh", "india", "bihar", "motihari", "kesariya")

        # 3. Update Site
        sites.update_site("1")

        # 4. Delete Site
        sites.delete_site("ramesh1")