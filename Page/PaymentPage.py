from Page.BasePage import BasePage





class PaymentPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def gotoExplore(self):
        self.click("Explore_XPATH")
        pass

