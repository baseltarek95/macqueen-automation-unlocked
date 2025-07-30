import time

from Page.BasePage import BasePage



class ProfilePage(BasePage):

        def __init__(self, driver):
            super().__init__(driver)

        def SignIn_Method(self):
            self.click("SignInBtn_XPATH")
            self.click("MobileText_XPATH")
            self.type("MobileText_XPATH", "1128097000")
            self.click("Password_ANDROID_UIAUTOMATOR")
            self.type("Password_ANDROID_UIAUTOMATOR", "H@rrypotter2")
            self.click("ContinueBTN_ANDROID_UIAUTOMATOR")
            return self
