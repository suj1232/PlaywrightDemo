from playwright.sync_api import Page,expect
from Constants.constants import baseurl
from Constants import constants
from Pages.LoginPage import LoginPage
from Pages.dashboard import Dashboard
from Pages.homepage import HomePageClass
from utilities.excel_read import ExcelRead
class TestNewUser:
    def test_new_user(self,page:Page):
        page.goto(constants.baseurl)
        log = LoginPage(page)
        log.enter_username("admin")
        log.enter_password("admin")
        log.enter_login()
        dashboard = Dashboard(page)
        dashboard.click_admin_icon()
        homepage_obj=HomePageClass(page)
        homepage_obj.enter_new_button()
        #homepage_obj.enter_new_username("sujeesh124")
        #homepage_obj.enter_new_password("2706193")
        excel=ExcelRead()
        user=excel.read_excel_data(3,1)
        password=excel.read_excel_data(3,2)
        homepage_obj.enter_user_type()
        homepage_obj.enter_save_button()
        expect(homepage_obj.New_Alert).to_be_visible()

    def test_new_user_chaining(self,page:Page):
        page.goto(constants.baseurl)
        excel = ExcelRead()
        user = excel.read_excel_data(3, 1)
        password = excel.read_excel_data(3, 2)
        log =LoginPage(page)
        (log
         .enter_username("admin")
         .enter_password("admin")
         .enter_login()
         .click_more_info()
         .enter_new_button()
         .enter_new_username("sujeesh1")
         .enter_new_password("abc123")
         .enter_new_user_type()
         .enter_save_button())
        #homepage_obj.enter_new_username("sujeesh124")
        #homepage_obj.enter_new_password("2706193")
        homepage_obj=HomePageClass(page)  #LOGIN PAGE IS NOT DIRECTLY CONNECTED WITH hOME PAGE.THUS THE VARIABLE NEW ALERT CANNOT BE ACCESS USING LOG OBJECT DIRECTLY
        expect(homepage_obj.New_alert).to_be_visible()
