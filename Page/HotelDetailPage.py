from Page.BasePage import BasePage
from Page.RoomSelectionPage import RoomSelectionPage


class HotelDetailPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def SelectRoom(self):
        self.click("RoomSelectButton_XPATH")
        return RoomSelectionPage(self.driver)


