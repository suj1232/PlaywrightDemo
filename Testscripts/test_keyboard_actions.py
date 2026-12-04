from playwright.sync_api import Page,expect

class TestKeyboardActions:
    def test_type(self,page:Page):
        page.goto("https://selenium.qabible.in/simple-form-demo.php")
        page.wait_for_timeout(3000)
        page.get_by_placeholder("message").type("Hello World")
        page.wait_for_timeout(3000)

    def test_press_enter(self,page:Page):
        page.goto("https://selenium.qabible.in/simple-form-demo.php")
        page.wait_for_timeout(3000)
        msg=page.get_by_placeholder("message")
        msg.type("Hello World")
        msg.press("Control+A")
        page.wait_for_timeout(3000)
        msg.press("Delete")
        page.wait_for_timeout(3000)
        msg.type("Hello World")
        msg.press("Backspace")
        page.wait_for_timeout(3000)
        msg.press("Tab")
        msg.press("Enter")
        page.wait_for_timeout(3000)
