class Dashboard:
    def __init__(self,page):
        self.page = page
        self.slide_container=page.locator("//div[@class='col-lg-3 col-6']")
        self.slide_count=self.slide_container.count()
        self.admin_icon=page.locator("//a[@data-toggle='dropdown']")
        self.admin_logout=page.locator("//a[@class='dropdown-item']").nth(1)
        self.more_info=page.locator("//a[@class='small-box-footer']").nth(1)
    def click_admin_icon(self):
        self.admin_icon.click()
        return self
    def click_admin_logout(self):
        from Pages.LoginPage import LoginPage
        self.admin_logout.click()
        return Dashboard(self.page)   #page chaining executed


    def click_more_info(self):
        from Pages.homepage import HomePageClass
        self.more_info.click()
        return HomePageClass(self.page)
#from login page we came to dashboard using enter_login
#from dashboard we go back to login page using click_admin_logout
#thus these two pages are performing a circular import