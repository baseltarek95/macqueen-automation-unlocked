import time

from Page.BasePage import BasePage
from Page.BookingDetailsPage import BookingDetailsPage


class PaymentPage(BasePage):

        def __init__(self, driver):
            super().__init__(driver)

        # 1. Change payment method
        def tap_change_method(self):
            self.click("ChangePaymentMethod_ACCESSIBILITY_ID")
            return self  # stays on same page

        #Get discount
        def enter_promo_code(self):
            self.click("UsePromo_ANDROID_UIAUTOMATOR")
            self.click("Coupon_discount_XPATH")
            self.type("Coupon_discount_XPATH","Basel")
            self.click("CouponDiscountBtn_ACCESSIBILITYID")
            return self

        def tap_redeem_qitaf(self):
            self.click("RedeemQitaf_XPATH")
            self.click("QitafPhone_XPATH")
            self.type("QitafPhone_XPATH","508932570")
            self.click("VerifyQitaf_XPATH")
            return self

        #Payment Buttons
        def PayCardBtn(self):
            self.click("PayCardBtn_XPATH")

        def PayGoogleBtn(self):
            self.click("PayGoogleBtn_XPATH")
            self.click("Pay_ANDROID_UIAUTOMATOR")
            self.click("CheckoutTextBox_XPATH")
            self.type("CheckoutTextBox_XPATH","Checkout1!")
            self.driver.press_keycode(66)
            self.click("ContinueBtn_XPATH")
            return BookingDetailsPage(self.driver)
