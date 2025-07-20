from Page.BasePage import BasePage
from Page.OccupantsPage import OccupantsPage


class DatePickerPage(BasePage):
    def __init_DatePicker_(self, driver):
        super().__init__(driver)

    def DatePicker(self):
        self.click("fromDate_ACCESSIBILITYID")
        self.click("toDate_ACCESSIBILITYID")
        self.click("NextBtn_ACCESSIBILITYID")
        return OccupantsPage(self.driver)
