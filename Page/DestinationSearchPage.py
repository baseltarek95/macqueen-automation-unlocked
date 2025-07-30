from appium.webdriver.common.appiumby import AppiumBy
from Page.BasePage import BasePage
from Page.DatePickerPage import DatePickerPage


class DestinationSearchPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def searchCity(self, city: str):
        self.click("Destination_ANDROID_UIAUTOMATOR")
        self.type("SearchText_XPATH", city)
        ua = f'new UiSelector().descriptionContains("{city}")'
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, ua).click()
        return DatePickerPage(self.driver)

    def searchHotel(self, city):
        self.click("Destination_ANDROID_UIAUTOMATOR")
        self.type("SearchText_XPATH", city)
        ua = f'new UiSelector().descriptionContains("{city}")'
        self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, ua).click()
        return DatePickerPage(self.driver)
