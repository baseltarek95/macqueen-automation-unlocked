from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException


class ScrollUtil:

    @staticmethod
    def scroll_to_text(description: str, driver):
        ui = (
            'new UiScrollable(new UiSelector()'
            '.scrollable(true).instance(0))'
            f'.scrollIntoView(new UiSelector()'
            f'.descriptionContains("{description}").instance(0))'
        )
        return driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, ui)


    @staticmethod
    def swipeUp(howManySwipes,driver):
        for i in range(1,howManySwipes+1):
            driver.swipe(514, 600, 514, 200, 1000)

    @staticmethod
    def swipeDown(howManySwipes,driver):
        for i in range(1, howManySwipes + 1):
            driver.swipe(514, 500, 514, 800, 1000)

    @staticmethod
    def swipeLeft(howManySwipes,driver):
        for i in range(1, howManySwipes + 1):
            driver.swipe(900, 600, 200, 600, 1000)

    @staticmethod
    def swipeRight(howManySwipes,driver):
        for i in range(1, howManySwipes + 1):
            driver.swipe(200, 600, 900, 600, 1000)