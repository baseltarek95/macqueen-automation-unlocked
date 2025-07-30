import re

from appium.webdriver.common.appiumby import AppiumBy

from Page.BasePage import BasePage


class BookingDetailsPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    # ————————————————
    # FINAL PRICE
    # ————————————————
    def get_raw_price_desc(self) -> str:
        """
        Find the view whose content-desc contains 'Final price'
        and return the full blob.
        """
        el = self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().descriptionContains("Final price")'
        )
        return el.get_attribute("contentDescription")

    def get_final_price(self) -> float:
        """
        From the raw description pull out only the price number.
        E.g. "Price details\nPaid with google pay\nFinal price\n₺ 1295.48"
        → returns 1295.48
        """
        desc = self.get_raw_price_desc()
        m = re.search(r"Final price\s*\n\s*([^\n]+)", desc)
        if not m:
            raise ValueError(f"Could not parse price from '{desc}'")
        # strip currency symbols and commas
        price_str = re.sub(r"[^\d.]", "", m.group(1))
        return float(price_str)


    # ————————————————
    # BOOKING CONFIRMATION MESSAGE
    # ————————————————
    def get_raw_confirmation_desc(self) -> str:
        """
        Find the view whose content-desc contains 'Confirmation number'
        and return the full blob (which also includes 'Completed', the two numbers, etc).
        """
        el = self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().descriptionContains("Confirmation number")'
        )
        return el.get_attribute("contentDescription")

    def get_confirmation_status(self) -> str:
        """
        From the confirmation blob pull out only the status text (e.g. "Completed").
        """
        desc = self.get_raw_confirmation_desc()
        # desc looks like:
        # "Confirmation number\nCompleted\n84392609725\nHotel confirmation number\n7953629324532"
        m = re.search(r"Confirmation number\s*\n\s*([^\n]+)", desc)
        if not m:
            raise ValueError(f"Could not parse confirmation status from '{desc}'")
        return m.group(1).strip()

