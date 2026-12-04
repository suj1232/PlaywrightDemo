from playwright.sync_api import Page,expect
from Constants.constants import baseurl
from Constants import constants
from Pages.LoginPage import LoginPage
from Pages.dashboard import Dashboard
from utilities.excel_read import ExcelRead
from utilities.json_readf import data
class TestLogin:
    def test_valid_login3(self,page:Page):
        page.goto(constants.baseurl)
        log=LoginPage(page)
        log.enter_username("admin")
        log.enter_password("ad")
        log.enter_login()
    def test_invalid_login(self,page:Page):
        page.goto(constants.baseurl)
        new_Log=LoginPage(page)
        new_Log.enter_username("admin")
        new_Log.enter_password("admin1")
        new_Log.enter_login()
        expect(new_Log.alert).to_be_visible()
        expect(new_Log.alert).to_contain_text("Invalid Username")
    def test_slide_count(self,page:Page):
        page.goto(constants.baseurl)
        log = LoginPage(page)
        log.enter_username("admin")
        log.enter_password("admin")
        log.enter_login()
        dashboard=Dashboard(page)
        expect(dashboard.slide_container).to_have_count(dashboard.slide_count)
    def test_admin_logout(self,page:Page):
        page.goto(constants.baseurl)
        log = LoginPage(page)
        log.enter_username("admin")
        log.enter_password("admin")
        log.enter_login()
        dashboard=Dashboard(page)
        dashboard.click_admin_icon()
        dashboard.click_admin_logout()
        expect(page).to_have_url(constants.baseurl)
        expect(page).to_have_title(" Login | 7rmart supermarket ")

       #data driven valid login from using excel.
    def test_data_driven(self,page:Page):
        page.goto(constants.baseurl)
        excel=ExcelRead()
        user_name=excel.read_excel_data(2,1)
        password=excel.read_excel_data(2,2)
        login=LoginPage(page)
        login.enter_username(user_name)
        page.wait_for_timeout(3000)
        login.enter_password(password)
        page.wait_for_timeout(3000)
        login.enter_login()
        page.wait_for_timeout(3000)
    def test_data_driven_json(self,page:Page):
        page.goto(constants.baseurl)
        user_name1=data["user_name"]
        password1=data["password"]
        login=LoginPage(page)
        login.enter_username(user_name1)
        login.enter_password(password1)
        page.wait_for_timeout(4000)
        login.enter_login()
        page.wait_for_timeout(4000)

    def test_admin_logout_chaining(self,page:Page):
        page.goto(constants.baseurl)
        log = LoginPage(page)
        log.enter_username("admin").enter_password("admin").enter_login().click_admin_icon().click_admin_logout()
        expect(page).to_have_url(constants.baseurl)
        expect(page).to_have_title(" Login | 7rmart supermarket ")

