from Page.BasePage import BasePage
from Page.HotelListPage import HotelListPage


class OccupantsPage(BasePage):
    def __init_DatePicker_(self, driver):
        super().__init__(driver)

    def set_adults(self, n):
        for i in range(n):
            self.click("setAdults_ANDROID_UIAUTOMATOR")
        return self

    def set_children(self, n):
        for i in range(n):
            self.click("setChildren_ANDROID_UIAUTOMATOR")
        return self

    def add_room(self,n):
        for i in range(n):
            self.click("setRoom_ACCESSIBILITYID")
        return self

    def tap_discover(self):
        self.click("DiscoverBtn_ACCESSIBILITYID")
        return HotelListPage(self.driver)


