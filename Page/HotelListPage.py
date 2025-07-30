import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException, StaleElementReferenceException

from Page.BasePage import BasePage
from Page.HotelDetailPage import HotelDetailPage
from Utilities import configReader
from Utilities.scroll_util import ScrollUtil


class HotelListPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    MAX_SCROLLS = 5

    def select_first_available_hotel(self) -> HotelDetailPage:
        locator = configReader.readConfig("locators", "HotelCard_XPATH")

        for scroll_count in range(self.MAX_SCROLLS):
            cards = self.driver.find_elements(AppiumBy.XPATH, locator)

            for idx, card in enumerate(cards):
                # guard against stale
                try:
                    desc = card.get_attribute("content-desc") or ""
                except StaleElementReferenceException:
                    # if this card disappeared, break out and re‑grab the list
                    break

                # skip fully‑booked
                if "All rooms are booked" in desc or "Sort ranking: null" in desc:
                    continue

                # click the live one
                self.clickIndex("HotelCard_XPATH", idx)
                return HotelDetailPage(self.driver)

            # none found in this batch → scroll/swipe to load more
            # you can tweak the coords for your device
            self.driver.swipe(start_x=500, start_y=1500,
                              end_x=500, end_y=300, duration=800)
            time.sleep(1)  # give it a moment to load new cards

        # after MAX_SCROLLS attempts, still nothing
        raise AssertionError("No available hotels found after scrolling")

    def select_sortRecommended(self):
        self.click("SortFilterBtn_XPATH")
        self.click("SortRecommendedBtn_XPATH")
        self.click("SortConfirmBtn_XPATH")
        return self

    def select_sortRating(self):
        self.click("SortFilterBtn_XPATH")
        self.click("SortRating_XPATH")
        self.click("SortConfirmBtn_XPATH")
        return self

    def select_sortDistance(self):
        self.click("SortFilterBtn_XPATH")
        self.click("SortDistance_XPATH")
        self.click("SortConfirmBtn_XPATH")
        return self

    def select_sortPrice(self):
        self.click("SortFilterBtn_XPATH")
        self.click("SortPrice_XPATH")
        self.click("SortConfirmBtn_XPATH")
        return self

    def select_filter_option(self, option_text: str):
        self.click("FilterBtn_ANDROID_UIAUTOMATOR")
        ScrollUtil.scroll_to_text(option_text, self.driver).click()
        self.click("ShowResults_XPATH")
        return self