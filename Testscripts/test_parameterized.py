import pytest
from playwright.sync_api import Page,expect
class TestParameterize:
    @pytest.mark.parametrize("username",['standard_user','problem_user'])
    def test_login_parameterize(self,page:Page,username):
        page.goto("https://www.saucedemo.com/")
        page.get_by_placeholder("Username").fill(username)
        page.wait_for_timeout(2000)
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.locator("#login-button").click()
        page.wait_for_timeout(2000)
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    @pytest.mark.parametrize("username,password", [
        ('standard_user','secret_sauce'),
        ('problem_user','secret_sauce')])
    def test_login_parameterize2(self, page: Page, username,password):
        page.goto("https://www.saucedemo.com/")
        page.get_by_placeholder("Username").fill(username)
        page.wait_for_timeout(2000)
        page.get_by_placeholder("Password").fill(password)
        page.locator("#login-button").click()
        page.wait_for_timeout(2000)
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


