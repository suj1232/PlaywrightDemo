#Debugging in python playwrights means identifying and fixing errors in our automation scripts by inspecting what happens during test execution.
# 1.Screenshots
# it helps to visually understand the browser state when something goes wrong.
from playwright.sync_api import Page,expect
from Constants.constants import baseurl
from Constants import constants
from Pages.LoginPage import LoginPage
from Pages.dashboard import Dashboard
from utilities.excel_read import ExcelRead
from utilities.json_readf import data
class TestDebugging:
    def test_valid_login(self,page:Page):
        page.goto(constants.baseurl)
        log=LoginPage(page)
        page.screenshot(path="screenshots/image1.png")
        log.enter_username("admin")
        log.enter_password("adminaa")
        log.enter_login()
        page.wait_for_timeout(2000)
        page.screenshot(path="screenshots/image2.png")
    def test_valid_login2(self,page:Page):
        page.goto(constants.baseurl)
        log=LoginPage(page)
        log.enter_username("admin")
        log.enter_password("adminf")
        log.enter_login()
        page.wait_for_timeout(2000)
        expect(page).to_have_title("gfgDashboard | 7rmart supermarket")
        expect(page).to_have_url("https://groceryapp.uniqassosiates.com/admin")



#1 Screenshot(to capture web page)
#Run command: pytest file_name::Class_name::test_case_name --screenshot only-on-failure

#2 VIDEO (Record actions)
#Run command: pytest file_name::Class_name::test_case_name --video=retain-on-failure

#3 Trace viewer
#(1.Screenshots before and after actions, 2.Locator information
#    3.console messages, 4.n/w requests, 5.Errors and exceptions)

#Run command: pytest file_name::Class_name::test_case_name --tracing=retain-on-failure
