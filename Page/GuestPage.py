from Page.BasePage import BasePage
from Page.PaymentPage import PaymentPage
from Utilities.scroll_util import ScrollUtil


class GuestPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def GuestInfo(self):
        self.click("FirstName_ANDROID_UIAUTOMATOR")
        self.type("FirstName_ANDROID_UIAUTOMATOR", "Basel")
        self.click("LastName_XPATH")
        self.type("LastName_XPATH", "Tarek")
        #ScrollUtil.swipeUp(2, self.driver)
        self.click("Email_ANDROID_UIAUTOMATOR")
        self.type("Email_ANDROID_UIAUTOMATOR", "Basel_tarek@hotmail.com")
        self.click("Number_XPATH")
        self.type("Number_XPATH", "01128097000")
        self.click("Nationality_ANDROID_UIAUTOMATOR")
        self.click("Text_box_XPATH")
        self.type("Text_box_XPATH","EG")
        self.click("Egypt_ACCESSIBILITYID")
        return self


    def  BusinessPurpose(self):
        self.click("BusinessPurpose_BUTTON")
        return self

    def ProceedToBuy(self):
        self.click("ProceedToPay_XPATH")
        return self

    def SelectPaymentGoogle(self):
        self.click("SelectGoogle_ANDROID_UIAUTOMATOR")
        return PaymentPage(self.driver)

    def SelectPaymentCard(self):
        self.click("SelectCard_ANDROID_UIAUTOMATOR")
        return PaymentPage(self.driver)







