# PaymentMethodPage.py
from BasePage import BasePage
from Page.PaymentPage import PaymentPage


class PaymentMethodPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)


    def PayCardInfo(self):
        self.click("CardNumber_ANDROID_UIAUTOMATOR")
        self.type("CardNumber_ANDROID_UIAUTOMATOR", "52846317863054")
        self.click("MonthYear_ANDROID_UIAUTOMATOR")
        self.type("MonthYear_ANDROID_UIAUTOMATOR", 1928)
        self.click("CVV_ANDROID_UIAUTOMATOR")
        self.type("CVV_ANDROID_UIAUTOMATOR", 987)
        return PaymentPage(self.driver)


