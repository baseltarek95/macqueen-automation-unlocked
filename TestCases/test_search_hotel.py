import pytest

from Page.HomeScreen import HomeScreen
from Utilities.scroll_util import ScrollUtil
from TestCases.BaseTest import BaseTest
from Utilities import dataProvider, scroll_util


class Test_SearchHotel(BaseTest):

    @pytest.mark.parametrize("city", dataProvider.get_data("LoginTest"))
    def test_searchHotel(self,city):
        home = HomeScreen(self.driver)
        detail = home.gotoExplore().searchCity(city).DatePicker().tap_discover().select_filter_option("Pool").select_first_available_hotel()
        ScrollUtil.swipeUp(3,self.driver)
        room_options= detail.SelectRoom()
        booking = (
            room_options.choose_cancellation(True).choose_Breakfast(True).tap_proceed().GuestInfo().ProceedToBuy().SelectPaymentGoogle().PayGoogleBtn())

        final_price = booking.get_final_price()
        status = booking.get_confirmation_status()

        # and assert or print:
        assert status.lower() == "completed"
        assert final_price > 0

        print(f"Booking completed ({status}) at price {final_price}")








