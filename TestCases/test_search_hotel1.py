import pytest

from Page.HomeScreen import HomeScreen
from Utilities.scroll_util import ScrollUtil
from TestCases.BaseTest import BaseTest
from Utilities import dataProvider, scroll_util


class Test_SearchHotel(BaseTest):

    @pytest.mark.parametrize("city", dataProvider.get_data("LoginTest"))
    def test_searchHotel(self,city):
        home = HomeScreen(self.driver)
        home.gotoProfile().SignIn_Method()








