class HomePageClass:
    def __init__(self,page):
      self.page=page
      self.new_button=page.locator("//a[@class='btn btn-rounded btn-danger']")
      self.new_username=page.locator("#username")
      self.new_password=page.locator("#password")
      #self.user_type=page.select_option("#user_type",value="staff")
      self.user_type=page.locator("#user_type")
      self.Save_button=page.locator("//button[@name='Create']")
      self.New_alert=page.locator("//div[@class='alert alert-success alert-dismissible']")
      self.Search_button=page.locator("//button[@class='btn btn-rounded btn-primary']")
    def enter_new_button(self):
        self.new_button.click()
        return self
    def enter_new_username(self,new_username):
        self.new_username.fill(new_username)
        return self
    def enter_new_password(self,new_password):
        self.new_password.fill(new_password)
        return self

    def enter_new_user_type(self):
        self.user_type.select_option("staff")
        return self

    def enter_save_button(self):
        self.Save_button.click()
        return self

