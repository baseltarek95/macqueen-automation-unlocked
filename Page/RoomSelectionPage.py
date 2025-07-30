from Page.BasePage import BasePage
from Page.GuestPage import GuestPage


class RoomSelectionPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)


    def choose_cancellation(self, refundable: bool):
        if refundable:
            self.click("CancelFree_ACCESSIBILITYID")
        else:
            self.click("CancelNonRefund_ACCESSIBILITYID")
        return self

    def choose_Breakfast(self, breakfast: bool):
        if breakfast:
            self.click("MealBreakfast_XPATH")
        else:
            self.click("MealRoomOnly_ACCESSIBILITYID")
        return self

    def choose_HalfBoard(self, half_board: bool):
        if half_board:
            self.click("MealHalfBoard_XPATH")
        else:
            self.click("MealRoomOnly_ACCESSIBILITYID")
        return self

    def choose_FullBoard(self, full_board: bool):
        if full_board:
            self.click("MealFullBoard_XPATH")
        else:
            self.click("MealRoomOnly_ACCESSIBILITYID")
        return self


    def tap_proceed(self):
        self.click("ProceedBtn_ACCESSIBILITYID")
        # return whatever page comes next, e.g. BookingPage(self.driver)
        return GuestPage(self.driver)
