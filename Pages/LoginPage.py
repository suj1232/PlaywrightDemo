class LoginPage:
    def __init__(self,page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login = page.get_by_text("Sign In").nth(1)
        self.alert= page.locator("//div[@class='alert alert-danger alert-dismissible']")


    def enter_username(self,user1):
        self.username.fill(user1)
        return self

    def enter_password(self,password1):
        self.password.fill(password1)
        return self

    def enter_login(self):
        from Pages.dashboard import Dashboard
        self.login.click()
        return Dashboard(self.page)

#self - indicates current object's log
#obj = LoginPage(page)
    #def test_new(self,page:Page):
     #   page.goto()
      #  obj = LoginPage(page)