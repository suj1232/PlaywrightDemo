#Normal grouping strategies in playwright test cases
#1. Package based grouping: pytest package_name
#2. File based grouping: pytest package_name/file_name.py
#3. Class based grouping: pytest package_name/file_name.py::Class_name
#Customized grouping(Standerd suites)
#1. Smoke : To check whether the core functionality is perform well.
#2. Sanity : To validate a specific bug fix works as expected without breaking its immediate deppendencies
#3. Regression : To Re-run existing test cases to confirm any bugfix or update did not cause any side effect in it.
#4. End to End (Checkout): To validate an entire software workflow from start to finish under real world user conditions.
    #Ensures the performance of frontend, Backend, Databases and third party services

#pytest -m smoke    (To run test case with smoke marking or tag or label only)
#pytest -m "smoke and sanity"    (To run test cases with both markings)
#pytest -m "smoke or sanity"     (To run test cases with any one of the markings)


from playwright.sync_api import Page,expect
from Constants.constants import baseurl
from Constants import constants
from Pages.LoginPage import LoginPage
from Pages.dashboard import Dashboard
from utilities.excel_read import ExcelRead
from utilities.json_readf import data
import pytest
class TestLogin:
    @pytest.mark.smoke
    def test_valid_login3(self,page:Page):
        page.goto(constants.baseurl)
        log=LoginPage(page)
        log.enter_username("admin")
        log.enter_password("admin")
        log.enter_login()

    @pytest.mark.smoke
    def test_invalid_login(self,page:Page):
        page.goto(constants.baseurl)
        new_Log=LoginPage(page)
        new_Log.enter_username("admin")
        new_Log.enter_password("admin1")
        new_Log.enter_login()
        expect(new_Log.alert).to_be_visible()
        expect(new_Log.alert).to_contain_text("Invalid Username")
    @pytest.mark.sanity
    @pytest.mark.smoke
    def test_slide_count(self,page:Page):
        page.goto(constants.baseurl)
        log = LoginPage(page)
        log.enter_username("admin")
        log.enter_password("admin")
        log.enter_login()
        dashboard=Dashboard(page)
        expect(dashboard.slide_container).to_have_count(dashboard.slide_count)