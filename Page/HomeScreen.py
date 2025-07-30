from Page.BasePage import BasePage
from Page.DestinationSearchPage import DestinationSearchPage
from Page.ProfilePage import ProfilePage


class HomeScreen(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def gotoExplore(self):
        self.click("Explore_XPATH")
        return DestinationSearchPage(self.driver)

    def gotoSaved(self):
        self.click("Saved_XPATH")


    def gotoBookings(self):
        self.click("Bookings_XPATH")

    def gotoProfile(self):
        self.click("Profile_XPATH")
        return ProfilePage(self.driver)
